import subprocess
from pathlib import Path
import shutil

def render_vertical(source, caption, destination, font_size=52):
    ffmpeg = shutil.which("ffmpeg")
    if not ffmpeg:
        raise RuntimeError("FFmpeg is not installed or not on PATH.")
    source = str(Path(source))
    destination = str(Path(destination))
    Path(destination).parent.mkdir(parents=True, exist_ok=True)

    # Escape characters for FFmpeg drawtext.
    safe = caption.replace("\\", "\\\\").replace(":", "\\:").replace("'", "\\'").replace("%", "\\%").replace(",", "\\,")
    vf = (
        "scale=1080:1920:force_original_aspect_ratio=increase,"
        "crop=1080:1920,"
        f"drawtext=text='{safe}':fontcolor=white:fontsize={font_size}:"
        "borderw=4:bordercolor=black:x=(w-text_w)/2:y=h*0.72"
    )
    cmd = [ffmpeg, "-y", "-i", source, "-vf", vf, "-c:v", "libx264",
           "-preset", "veryfast", "-crf", "23", "-c:a", "aac", "-b:a", "128k",
           "-movflags", "+faststart", destination]
    proc = subprocess.run(cmd, capture_output=True, text=True)
    if proc.returncode:
        raise RuntimeError(proc.stderr[-2500:])
    return destination
