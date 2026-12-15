"""Start a temporary loopback-only ComfyUI instance and check its API."""
import json
import sys
from pathlib import Path
import socket
import subprocess
import time
from urllib.request import urlopen

with socket.socket() as sock:
    sock.bind(("127.0.0.1", 0))
    port = sock.getsockname()[1]

with subprocess.Popen([sys.executable, str(Path(__file__).resolve().parents[1] / "arcus.py"), "comfy", "--port", str(port), "--disable-all-custom-nodes"]) as server:
    try:
        for _ in range(180):
            if server.poll() is not None:
                raise RuntimeError(f"ComfyUI exited with code {server.returncode}")
            try:
                with urlopen(f"http://127.0.0.1:{port}/system_stats", timeout=3) as f:
                    stats = json.load(f)
            except OSError:
                time.sleep(1)
                continue
            print(stats["system"]["comfyui_version"], stats["devices"])
            with urlopen(f"http://127.0.0.1:{port}/object_info", timeout=10) as f:
                nodes = json.load(f)
            assert {"LoadImage", "SaveImage", "KSampler"} <= nodes.keys()
            print(len(nodes), "nodes registered")
            break
        else:
            raise TimeoutError("ComfyUI did not start within three minutes")
    finally:
        if server.poll() is None:
            server.terminate()
            try:
                server.wait(10)
            except subprocess.TimeoutExpired:
                server.kill()
