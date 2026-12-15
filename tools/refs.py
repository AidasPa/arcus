"""Search Commons, record web links, and cache selected previews locally."""
import argparse
from datetime import date
from hashlib import sha256
import html
import json
import os
from pathlib import Path
import re
from urllib.parse import urlencode, urlsplit
from urllib.request import Request, urlopen

AGENT = os.getenv("ARCUS_USER_AGENT", "Arcus/0.1 (local reference catalog; Python urllib)")
COMMONS = "https://commons.wikimedia.org/w/api.php?"
LIMIT = 8000000


def clean(value):
    return " ".join(html.unescape(re.sub(r"<[^>]+>", " ", value)).split())


def commons(query, limit):
    args = dict(action="query", format="json", generator="search", gsrnamespace=6,
                gsrsearch=query + " filetype:bitmap", gsrlimit=limit, prop="imageinfo",
                iiprop="url|extmetadata|size|mime|sha1", iiurlwidth=960)
    with urlopen(Request(COMMONS + urlencode(args), headers={"User-Agent": AGENT}), timeout=25) as f:
        data = json.load(f)
    if "error" in data:
        raise ValueError(data["error"])
    for p in data.get("query", {}).get("pages", {}).values():
        for info in p.get("imageinfo", []):
            if info["mime"] not in ("image/jpeg", "image/png", "image/webp"):
                continue
            def field(key):
                return clean(info.get("extmetadata", {}).get(key, {}).get("value", ""))
            yield dict(id=f"commons-{p['pageid']}", title=p["title"], page=info["descriptionurl"],
                       preview=info.get("thumburl"), original=info["url"], sha1=info["sha1"],
                       size=[info["width"], info["height"]], author=field("Artist"),
                       credit=field("Credit"), attribution=field("Attribution"),
                       restrictions=field("Restrictions"), license=field("LicenseShortName"),
                       terms=field("LicenseUrl"), captured=field("DateTimeOriginal"), query=query)


def fetch(row, root):
    url = row.get("preview")
    if not url or urlsplit(url).scheme != "https" or urlsplit(url).netloc not in {
        "upload.wikimedia.org", "thumb.wikimedia.org"
    }:
        raise ValueError("Only Commons preview URLs can be fetched")
    with urlopen(Request(url, headers={"User-Agent": AGENT}), timeout=25) as f:
        suffix = {"image/jpeg": ".jpg", "image/png": ".png", "image/webp": ".webp"}.get(f.headers.get_content_type())
        body = f.read(LIMIT + 1)
    if not suffix or not body or len(body) > LIMIT:
        raise ValueError("Invalid type, empty or oversized preview")
    digest = sha256(body).hexdigest()
    path = root / "previews" / (digest + suffix)
    path.parent.mkdir(exist_ok=True)
    path.write_bytes(body)
    row.update(local=path.relative_to(root).as_posix(), preview_sha256=digest)


def table(rows):
    columns = ["id", "subject", "view", "title", "page", "captured", "author",
               "license", "use", "notes", "local"]
    def cell(value):
        return html.escape(" ".join(value.split())).replace("|", "&#124;")
    lines = [" | ".join(columns), " | ".join(["---"] * len(columns))]
    for row in rows:
        lines.append(" | ".join(cell(row.get(c) or "—") for c in columns))
    return "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("work/references"))
    sub = parser.add_subparsers(dest="cmd", required=True)
    search = sub.add_parser("search")
    search.add_argument("query")
    search.add_argument("--limit", type=int, choices=range(1, 21), default=6)
    link = sub.add_parser("link")
    link.add_argument("url")
    link.add_argument("--title", required=True)
    for cmd in (search, link):
        cmd.add_argument("--subject", required=True)
    sub.add_parser("fetch").add_argument("id")
    sub.add_parser("table")
    args = parser.parse_args()
    root = args.root
    root.mkdir(parents=True, exist_ok=True)
    db = root / "index.json"
    rows = json.loads(db.read_text(encoding="utf-8")) if db.exists() else {}
    if args.cmd in ("search", "link"):
        if args.cmd == "link":
            if urlsplit(args.url).scheme != "https" or not urlsplit(args.url).hostname:
                parser.error("Provide a public HTTPS page link")
            new = [dict(id="web-" + sha256(args.url.encode()).hexdigest()[:16],
                        title=args.title, page=args.url)]
        else:
            new = commons(args.query, args.limit)
        for item in new:
            item.update(subject=args.subject, view="unknown", use="unreviewed",
                        notes="", accessed=date.today().isoformat())
            rows.setdefault(item["id"], item)
    elif args.cmd == "fetch":
        if args.id not in rows:
            parser.error("Unknown reference ID")
        fetch(rows[args.id], root)
    if args.cmd != "table":
        temp = db.with_suffix(".tmp")
        temp.write_text(json.dumps(rows, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        temp.replace(db)
    output = table(rows.values())
    (root / "index.md").write_text(output, encoding="utf-8")
    print(output, end="")


if __name__ == "__main__":
    main()
