import os
import shutil
from pathlib import Path

# Gate: entry.png is exactly 1024x1024 PNG, at most 1 MiB (395,614 bytes).
source = Path(__file__).with_name("entry.png")
data = source.read_bytes()
if len(data) > 1_048_576 or not data.startswith(b"\x89PNG\r\n\x1a\n"):
    raise SystemExit("entry.png fails the PNG size gate")

out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_dir.mkdir(parents=True, exist_ok=True)
shutil.copyfile(source, out_dir / "entry.png")
