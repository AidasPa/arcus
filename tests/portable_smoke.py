"""Exercise the documented commands from an unrelated project directory."""
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

root = Path(__file__).resolve().parents[1]


def run(cmd, action, spec, *args):
    output = subprocess.check_output([sys.executable, str(root/"arcus.py"), cmd, action,
                                      str(root/"examples"/(spec+".json")), *args], cwd=project)
    return json.loads(output)


with TemporaryDirectory(prefix="Scenery test ") as project:
    assert run("survey","coverage","survey")["counts"]["missing"] == 2
    assert abs(run("survey","register","survey")["points"]["door"]["error_m"]-.05) < 1e-9
    assert run("ground","plan","ground")["sizes"] == {"1024":1, "4096":2}
    assert run("ground","seams","ground")["complete"]
    sample = run("surface","paint","paint","--fade","0.03")["groups"]
    assert len(sample[0]["crossings_m"]) == 2 and sample[1]["alpha"] is None and sample[2]["alpha"] == 1
    assert not list(Path(project).iterdir())
    print("Passed five command examples from an empty project")

# A project can pass relative master and output paths to every paving step.
from PIL import Image
with TemporaryDirectory(prefix="Ground test ") as project:
    folder = Path(project)
    Image.new("RGB", (256,256), (101,112,124)).save(folder/"survey.png")
    Image.new("RGB", (256,256), (128,128,255)).save(folder/"normal.png")
    def project_run(*args):
        return json.loads(subprocess.check_output(
            [sys.executable, str(root/"arcus.py"), *args], cwd=folder))
    project_run("surface","detail","maps","--albedo","survey.png","--normal","normal.png",
                "--roughness","survey.png","--metres","2","--convention","gl","--evidence","test")
    spec = json.loads((root/"examples/paving.json").read_bytes())
    spec["detail_sets"] = {"aged":"maps"}
    (folder/"paving.json").write_text(json.dumps(spec),encoding="utf8")
    report = project_run("ground","build","paving.json","survey.png","build")
    assert report["area_m2"] == 63 and report["outside_mask_changes"] == 0
    assert project_run("ground","seams","paving.json","--from-build","build")["complete"]
    (folder/"renders").mkdir()
    (folder/"renders"/"one.png").write_bytes((folder/"build/base.png").read_bytes())
    assert project_run("proofs","renders","proofs")[0]["bytes"] < 5_000_000
    print("Passed project-relative ground, detail and proof commands")
