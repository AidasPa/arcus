"""Check a single Arcus SDK or Community ZIP, or archive an already compiled folder."""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path, PureWindowsPath
import posixpath
import shutil
import struct
import tempfile
from urllib.parse import unquote
from xml.etree import ElementTree as ET
import zipfile


def require(condition, message):
    if not condition:
        raise ValueError(message)


def safe(name):
    name = name.replace("\\", "/")
    require(not PureWindowsPath(name).drive and all(
        p and p not in (".", "..") and not p.endswith((" ", ".")) and
        not any(c in '<>:"|?*' or ord(c) < 32 for c in p) and
        p.split(".")[0].upper() not in RESERVED for p in name.split("/")
    ), f"Unsafe package path {name!r}")
    return name


RESERVED = {"AUX", "NUL", "CON", "PRN"} | {f"{p}{i}" for p in ("COM", "LPT") for i in range(1, 10)}


def index(names):
    result = {}
    for name in names:
        key = safe(name).casefold()
        require(key not in result, f"Duplicate or case collision at {name}")
        result[key] = name
    return result


def digest(path):
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def identify(names):
    manifests = [k for k in names if k.endswith("/manifest.json") and k.count("/") == 1]
    definitions = [k for k in names if k.startswith("packagedefinitions/") and
                   k.endswith(".xml") and k.count("/") == 1]
    if len(manifests) == 1 and not definitions:
        return "community", manifests[0]
    if len(definitions) == 1 and not manifests:
        return "sdk", definitions[0]
    raise ValueError("Expected one SDK project or a single compiled package folder")


def sdk(z, files, definition):
    def resolve(base, ref):
        relative = unquote(ref).replace("\\", "/")
        key = safe(posixpath.normpath(posixpath.join(posixpath.dirname(base), relative))).casefold()
        require(key in files, f"{base} references missing {ref}")
        return key

    def xml(k):
        return ET.fromstring(z.read(files[k]))

    package = xml(definition)
    require(package.tag == "AssetPackage" and package.get("Version"), "Invalid AssetPackage")
    projects = [k for k in files if "/" not in k and k.endswith(".xml") and xml(k).tag == "Project"]
    require(len(projects) == 1 and any(resolve(projects[0], p.text) == definition
            for p in xml(projects[0]).findall("./Packages/Package")), "Missing SDK project link")
    models, placed, projected, near = set(), set(), set(), {}
    detail = Counter()
    for k in sorted(files):
        if not k.startswith("packagesources/") or not k.endswith(".xml") or k.endswith(".png.xml"):
            continue
        root = xml(k)
        if root.tag == "ModelInfo":
            guid = root.attrib["guid"].casefold()
            require(guid not in models, f"Duplicate model GUID in {k}")
            models.add(guid)
            lods = [resolve(k, node.attrib["ModelFile"]) for node in root.findall("./LODS/LOD")]
            require(lods, f"No LOD in {k}")
            near[lods[0]] = guid
            detail["single_lod"] += len(lods) == 1
        for obj in root.iter("LibraryObject"):
            placed.add(obj.attrib["name"].casefold())
        for item in root.iter("ProjectedMesh"):
            for obj in item.iter("LibraryObject"):
                projected.add(obj.attrib["name"].casefold())
        for tag, attr, enabled in [("Runway", "transparent", "FALSE"), ("TaxiwayPath", "drawSurface", "TRUE"),
                                   ("TaxiwayParking", "drawDirt", "TRUE")]:
            detail["native_" + attr] += sum(el.get(attr, "").upper() == enabled for el in root.iter(tag))
    require(models, "No SDK model library found")
    detail.update(models=len(models), projected=len(projected), unplaced=len(models-placed))
    images = set()
    warnings = []
    for k in sorted(files):
        if not k.endswith(".gltf"):
            continue
        detail["gltf"] += 1
        doc = json.loads(z.read(files[k]))
        for buf in doc["buffers"]:
            ref = resolve(k, buf["uri"])
            require(z.getinfo(files[ref]).file_size == buf["byteLength"], f"Buffer size mismatch in {k}")
        for image in doc.get("images", []):
            images.add(resolve(k, image["uri"]))
        if k not in near or near[k] in projected:
            continue
        has_maps = False
        has_uv = False
        for p in (p for mesh in doc["meshes"] for p in mesh["primitives"]):
            material = doc["materials"][p["material"]]
            pbr = material.get("pbrMetallicRoughness", {})
            attrs = p["attributes"]
            has_uv |= any(key.startswith("TEXCOORD_") for key in attrs)
            for slot in ("baseColorTexture", "metallicRoughnessTexture", "normalTexture",
                         "emissiveTexture", "occlusionTexture"):
                binding = pbr.get(slot, material.get(slot))
                if binding is None:
                    continue
                has_maps = True
                tex = binding["index"]
                require(0 <= tex < len(doc.get("textures", [])), f"Invalid {slot} index in {k}")
                image = doc["textures"][tex]["source"]
                require(0 <= image < len(doc.get("images", [])), f"Invalid {slot} image in {k}")
                transform = binding.get("extensions", {}).get("KHR_texture_transform", {})
                uv = "TEXCOORD_" + str(transform.get("texCoord", binding.get("texCoord", 0)))
                if uv not in attrs:
                    warnings.append(f"Missing {uv} for {slot} on material {p['material']} in {k}")
            if "normalTexture" in material and not {"NORMAL", "TANGENT", "TEXCOORD_0"} <= attrs.keys():
                warnings.append(f"Check normal map attributes in {k}")
            detail["near_static_primitives"] += 1
            detail["near_static_pbr"] += all(key in pbr for key in ("baseColorTexture", "metallicRoughnessTexture")) and "normalTexture" in material
            if "baseColorTexture" not in pbr and material.get("alphaMode") == "BLEND":
                warnings.append(f"Check untextured transparent panel in {k}")
        # A lost material may leave no image URI for the archive checker to follow.
        if not has_maps:
            detail["near_static_untextured"] += 1
            state = "UVs present" if has_uv else "no UVs"
            warnings.append(f"No texture bindings ({state}) in {k}. Confirm intentional flat colour")
    textures = {}
    for k in sorted(images):
        if k.endswith(".png"):
            with z.open(files[k]) as f:
                header = f.read(24)
            require(header.startswith(b"\x89PNG\r\n\x1a\n") and header[12:16] == b"IHDR", f"Invalid PNG header in {k}")
            key = posixpath.basename(k)
            require(key not in textures, f"Ambiguous compiled texture name {key}")
            textures[key] = struct.unpack(">II", header[16:24])
    require(not projected-models, "Projected meshes reference missing models")
    return dict(version=package.attrib["Version"], package=Path(definition).stem, counts=detail,
                external_guids=sorted(placed-models), review=sorted(set(warnings))), textures


def community(z, files, manifest):
    root = manifest.split("/")[0]
    prefix = root + "/"
    require(all(k.startswith(prefix) for k in files), "Unexpected files outside package")
    data = json.loads(z.read(files[manifest]))
    require(data.get("content_type", "").upper() == "SCENERY", "Expected compiled scenery")
    layout = prefix + "layout.json"
    entries = json.loads(z.read(files[layout]))["content"]
    listed = index(entry["path"] for entry in entries)
    actual = {k[len(prefix):] for k in files if k not in (manifest, layout)}
    diff = actual ^ listed.keys()
    require(not diff, f"Layout mismatch at {sorted(diff)[:5]}")
    for item in entries:
        k = prefix + safe(item["path"]).casefold()
        require(z.getinfo(files[k]).file_size == item["size"], f"Layout size mismatch for {k}")
    bgl = [k for k in files if k.endswith(".bgl") and z.getinfo(files[k]).file_size > 0]
    require(bgl, "No nonempty BGL found")
    textures = {}
    for k in sorted(actual):
        if not k.endswith(".ktx2"):
            continue
        with z.open(files[prefix+k]) as stream:
            header = stream.read(80 + 32*24)
        require(len(header) >= 80 and header.startswith(b"\xabKTX 20\xbb\r\n\x1a\n"), f"Bad KTX2 header in {k}")
        w, h, _, _, _, levels = struct.unpack_from("<6I", header, 20)
        require(w and h and levels == max(w, h).bit_length(), f"Check dimensions and mip count in {k}")
        end = 80 + levels*24
        require(len(header) >= end, f"Missing KTX2 level index in {k}")
        size = z.getinfo(files[prefix+k]).file_size
        for start, length, _ in sorted(struct.iter_unpack("<QQQ", header[80:end])):
            require(start >= end and length and start + length <= size, f"Invalid KTX2 level range in {k}")
            end = start + length
        key = posixpath.basename(k)[:-5]
        require(key not in textures, f"Ambiguous compiled texture name {key}")
        textures[key] = (w, h)
    return dict(package=root, version=data["package_version"], bgl=len(bgl), layout_entries=len(actual)), textures


def inspect(path):
    with zipfile.ZipFile(path) as z:
        members = []
        for entry in z.infolist():
            safe(entry.filename.rstrip("/"))
            require((entry.external_attr >> 16) & 0o170000 != 0o120000, "Symbolic link in ZIP")
            if not entry.is_dir():
                members.append(entry.filename)
        files = index(members)
        kind, key = identify(files)
        info, textures = (sdk if kind == "sdk" else community)(z, files, key)
        bad = z.testzip()
        require(bad is None, f"CRC failed for {bad}")
        info.update(kind=kind, files=len(files), bytes=path.stat().st_size, sha256=digest(path),
                    unpacked_bytes=sum(m.file_size for m in z.infolist()),
                    texture_sizes=Counter(f"{w}x{h}" for w, h in textures.values()))
    return info, textures


def check(path, source=None):
    report, actual = inspect(path)
    if source:
        wanted, textures = inspect(source)
        require(report["kind"] == "community" and wanted["kind"] == "sdk", "Compare a Community ZIP to SDK source")
        for key in ("package", "version"):
            require(report[key] == wanted[key], f"Different {key}: {report[key]} vs {wanted[key]}")
        missing = sorted(k for k, size in textures.items() if actual.get(k) != size)
        require(not missing, f"{len(missing)} missing or resized KTX2 textures: {missing[:5]}")
        report.update(matched_png=len(textures), source_sha256=wanted["sha256"],
                      source_review=wanted["review"])
    return report


def wrap(folder, output, source=None):
    folder = folder.resolve()
    require(folder.is_dir() and folder.name, "Select a compiled package folder")
    require(output.suffix.lower() == ".zip" and not output.exists() and
            folder not in output.resolve().parents, "Choose a new ZIP outside the input folder")
    paths = {}
    for p in folder.rglob("*"):
        require(not p.is_symlink(), f"Link inside package: {p}")
        if p.is_file() and p.name not in {".DS_Store", "Thumbs.db", "desktop.ini"}:
            paths[p.relative_to(folder).as_posix()] = p
    keys = index(paths)
    require({"layout.json", "manifest.json"} <= keys.keys(), "Expected compiled folder containing layout.json and manifest.json")
    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=output.parent) as tmp:
        path = Path(tmp) / "community.zip"
        with zipfile.ZipFile(path, "w") as z:
            for name in sorted(paths):
                item = zipfile.ZipInfo(safe(folder.name + "/" + name))
                item.create_system = 3
                item.external_attr = 0o100644 << 16
                item.compress_type = zipfile.ZIP_DEFLATED
                item.file_size = paths[name].stat().st_size
                with paths[name].open("rb") as src, z.open(item, "w") as dst:
                    shutil.copyfileobj(src, dst, 1024 * 1024)
        report = check(path, source)
        require(report["kind"] == "community", "Expected a Community package")
        path.replace(output)
    return report


def inventory(folder):
    require(folder.is_dir(), "Select a project folder")
    groups = {}
    # Metadata only. Newest write time is not proof of validation or mounting.
    for path in sorted(folder.rglob("*")):
        ext = path.suffix.lower()
        kind = {".blend": "scene", ".png": "image", ".jpg": "image", ".zip": "unknown_zip"}.get(ext)
        if not kind or path.is_symlink() or not path.is_file():
            continue
        version = None
        if ext == ".zip":
            try:
                with zipfile.ZipFile(path) as z:
                    names = index(i.filename for i in z.infolist() if not i.is_dir())
                    kind, key = identify(names)
                    data = z.read(names[key])
                    version = (json.loads(data)["package_version"] if kind == "community"
                               else ET.fromstring(data).attrib["Version"])
            except (KeyError, OSError, TypeError, ValueError, RuntimeError, zipfile.BadZipFile, ET.ParseError):
                kind = "unknown_zip"
        stat = path.stat()
        item = dict(path=path.relative_to(folder).as_posix(), bytes=stat.st_size,
                    modified_ns=stat.st_mtime_ns, version=version)
        if kind not in groups or groups[kind]["modified_ns"] < stat.st_mtime_ns:
            groups[kind] = item
    return dict(latest_by_write_time=groups, verified=False)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("inventory", help="Latest scene, image and ZIP types by write time").add_argument("path", type=Path)
    for cmd in ("check", "zip"):
        parser = sub.add_parser(cmd, help="Validate archive" if cmd == "check" else "Wrap compiled folder")
        parser.add_argument("path", type=Path)
        if cmd == "zip":
            parser.add_argument("output", type=Path)
        parser.add_argument("--source", type=Path, help="Compare Community version and KTX2 coverage to a matching SDK ZIP")
    a = p.parse_args()
    try:
        if a.cmd == "inventory":
            result = inventory(a.path)
        elif a.cmd == "check":
            result = check(a.path, a.source)
        else:
            result = wrap(a.path, a.output, a.source)
    except (ValueError, KeyError, TypeError, IndexError, OSError, RuntimeError, struct.error,
            zipfile.BadZipFile, ET.ParseError) as e:
        p.error(f"Package check failed: {e}")
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
