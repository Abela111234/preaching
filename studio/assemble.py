from __future__ import annotations

import json
import shutil
import subprocess
from pathlib import Path


def assemble_video(project_root: str | Path, silent_video: str | Path, narration_audio: str | Path) -> Path:
    root = Path(project_root).expanduser().resolve()
    silent_video = Path(silent_video).expanduser().resolve()
    narration_audio = Path(narration_audio).expanduser().resolve()
    ffmpeg = shutil.which("ffmpeg")
    ffprobe = shutil.which("ffprobe")
    if not ffmpeg or not ffprobe:
        raise RuntimeError("FFmpeg and ffprobe must be installed and available on PATH.")
    if not silent_video.exists() or not narration_audio.exists():
        raise FileNotFoundError("The silent video or narration audio file is missing.")

    output_dir = root / "export"
    output_dir.mkdir(parents=True, exist_ok=True)
    output = output_dir / "final_draft.mp4"
    command = [
        ffmpeg, "-hide_banner", "-loglevel", "error", "-y",
        "-i", str(silent_video), "-i", str(narration_audio),
        "-map", "0:v:0", "-map", "1:a:0",
        "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
        "-shortest", "-movflags", "+faststart", str(output),
    ]
    completed = subprocess.run(command, capture_output=True, text=True)
    if completed.returncode != 0:
        raise RuntimeError(f"FFmpeg assembly failed: {completed.stderr[-3000:]}")

    probe = subprocess.run(
        [ffprobe, "-v", "error", "-show_streams", "-show_format", "-of", "json", str(output)],
        capture_output=True, text=True, check=True,
    )
    metadata = json.loads(probe.stdout)
    streams = metadata.get("streams", [])
    video_stream = next((s for s in streams if s.get("codec_type") == "video"), None)
    audio_stream = next((s for s in streams if s.get("codec_type") == "audio"), None)
    diagnostics = {
        "file": str(output),
        "exists": output.exists(),
        "size_bytes": output.stat().st_size if output.exists() else 0,
        "has_video_stream": video_stream is not None,
        "has_audio_stream": audio_stream is not None,
        "width": video_stream.get("width") if video_stream else None,
        "height": video_stream.get("height") if video_stream else None,
        "duration_seconds": float(metadata.get("format", {}).get("duration", 0)),
        "technical_status": "complete" if output.exists() and video_stream and audio_stream else "incomplete",
    }
    (root / "logs/technical_diagnostics.json").write_text(
        json.dumps(diagnostics, indent=2), encoding="utf-8"
    )
    if diagnostics["technical_status"] != "complete":
        raise RuntimeError(f"Export failed objective file-integrity checks: {diagnostics}")
    return output
