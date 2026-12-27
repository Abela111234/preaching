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
    def duration_seconds(path: Path) -> float:
        probe = subprocess.run(
            [ffprobe, "-v", "error", "-show_entries", "format=duration",
             "-of", "default=noprint_wrappers=1:nokey=1", str(path)],
            capture_output=True, text=True, check=True,
        )
        return float(probe.stdout.strip())

    video_duration = duration_seconds(silent_video)
    audio_duration = duration_seconds(narration_audio)
    # Preserve the entire narration and the entire storyboard. If the audio is
    # longer, hold the final frame; if the video is longer, pad the audio with
    # silence. -shortest then ends only after both streams are complete.
    video_pad = max(0.0, audio_duration - video_duration) + 0.15
    filter_parts = []
    if video_pad > 0.15:
        filter_parts.append(
            f"[0:v]tpad=stop_mode=clone:stop_duration={video_pad:.3f}[v]"
        )
    else:
        filter_parts.append("[0:v]null[v]")
    filter_parts.append("[1:a]apad[a]")
    command = [
        ffmpeg, "-hide_banner", "-loglevel", "error", "-y",
        "-i", str(silent_video), "-i", str(narration_audio),
        "-filter_complex", ";".join(filter_parts),
        "-map", "[v]", "-map", "[a]",
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
        "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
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
