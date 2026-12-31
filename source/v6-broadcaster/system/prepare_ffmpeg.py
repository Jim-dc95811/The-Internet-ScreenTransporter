"""Download the pinned FFmpeg vendor package on first launch."""
import hashlib
from pathlib import Path
import shutil
import sys
import tempfile
import urllib.request
import zipfile

URL = "https://github.com/GyanD/codexffmpeg/releases/download/9.1/ffmpeg-9.1-essentials_build.zip"
ARCHIVE_SHA = "b9bbbb3acece000cbeec994f856649354e52c773807841e78908374b24d658fd"
FILES = {
    "ffmpeg.exe": "ed8f66cb877087a96f5bbb40a2944f0e764f2ad8870d5cb647360d912e62bc07",
    "ffprobe.exe": "df0199f606faa88e9ad192732a7c3987acfb647663534c297772e17730611a08",
}
TOOLS = Path(__file__).resolve().parent / "tools"

def sha(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()

def prepare():
    if all((TOOLS / n).is_file() and sha(TOOLS / n) == h for n, h in FILES.items()):
        return
    print("Downloading FFmpeg 9.1 Essentials directly from Gyan's official release (114 MB)...", flush=True)
    TOOLS.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="screen-transporter-ffmpeg-") as tmp:
        tmp = Path(tmp)
        archive = tmp / "ffmpeg.zip"
        req = urllib.request.Request(URL, headers={"User-Agent": "ScreenTransporter-Internet-Edition/1.0"})
        with urllib.request.urlopen(req, timeout=90) as src, archive.open("wb") as out:
            shutil.copyfileobj(src, out)
        if sha(archive) != ARCHIVE_SHA:
            raise RuntimeError("FFmpeg vendor archive checksum mismatch.")
        print("Vendor archive verified. Installing in this folder only...", flush=True)
        with zipfile.ZipFile(archive) as z:
            for name, expected in FILES.items():
                members = [m for m in z.infolist() if not m.is_dir() and m.filename.endswith("/bin/" + name)]
                if len(members) != 1:
                    raise RuntimeError("Unexpected vendor archive layout: " + name)
                with z.open(members[0]) as src, (tmp / name).open("wb") as dst:
                    shutil.copyfileobj(src, dst)
                if sha(tmp / name) != expected:
                    raise RuntimeError("Unexpected vendor binary checksum: " + name)
            for name in FILES:
                shutil.copy2(tmp / name, TOOLS / name)
            for name in ("LICENSE", "README.txt"):
                matches = [m for m in z.infolist() if not m.is_dir() and m.filename.rsplit("/", 1)[-1] == name]
                if len(matches) == 1:
                    with z.open(matches[0]) as src, (TOOLS / name).open("wb") as dst:
                        shutil.copyfileobj(src, dst)
    print("FFmpeg ready. This download is not repeated on later launches.", flush=True)

if __name__ == "__main__":
    try:
        prepare()
    except Exception as e:
        print("FFmpeg setup failed:", e, file=sys.stderr)
        sys.exit(1)
