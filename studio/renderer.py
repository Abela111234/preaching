from __future__ import annotations

import hashlib
import io
import json
import math
import re
import shutil
import subprocess
from pathlib import Path
from typing import Any

from PIL import Image, ImageDraw, ImageFont


SOURCE_ARTIFACTS = (
    "story/final_story.json",
    "storyboard/storyboard.json",
    "production/production_plan.json",
    "assets/vector_assets.json",
)


def source_fingerprint(project_root: str | Path) -> str:
    """Hash every structured input that affects the deterministic video render."""
    root = Path(project_root).expanduser().resolve()
    digest = hashlib.sha256()
    for relative_path in SOURCE_ARTIFACTS:
        path = root / relative_path
        if not path.is_file():
            raise FileNotFoundError(f"Render source artifact is missing: {path}")
        digest.update(relative_path.encode("utf-8"))
        digest.update(b"\\0")
        with path.open("rb") as source:
            for chunk in iter(lambda: source.read(1024 * 1024), b""):
                digest.update(chunk)
    return digest.hexdigest()


def _safe_svg(svg: str) -> str:
    if not re.search(r"<svg(?:\s|>)", svg, re.IGNORECASE):
        raise ValueError("Asset does not contain an SVG root element.")
    forbidden = [
        r"<\s*script", r"<\s*foreignObject", r"<\s*image",
        r"<\s*iframe", r"\son\w+\s*=", r"(?:href|xlink:href)\s*=\s*['\"](?:https?:|file:|data:)",
        r"<!ENTITY", r"<!DOCTYPE",
    ]
    for pattern in forbidden:
        if re.search(pattern, svg, re.IGNORECASE):
            raise ValueError("SVG asset contains a disallowed active or external resource.")
    return svg


def _font(size: int, bold: bool = True) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    candidates = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation2/LiberationSans-Bold.ttf",
    ]
    for candidate in candidates:
        try:
            return ImageFont.truetype(candidate, size=size)
        except OSError:
            pass
    return ImageFont.load_default()


def _ease_out_cubic(value: float) -> float:
    value = max(0.0, min(1.0, value))
    return 1.0 - (1.0 - value) ** 3


def _animation_state(name: str, local_t: float, duration: float) -> tuple[float, float, float]:
    """Return (scale, dx_fraction, alpha) for a layer at local scene time."""
    name = (name or "fade").lower()
    enter_duration = 0.65
    p = _ease_out_cubic(local_t / enter_duration) if enter_duration else 1.0
    if name == "pop":
        return (0.15 + 0.85 * p, 0.0, min(1.0, local_t / 0.25))
    if name == "slide_up":
        return (1.0, 0.18 * (1.0 - p), min(1.0, local_t / 0.3))
    if name == "slide_left":
        return (1.0, -0.35 * (1.0 - p), min(1.0, local_t / 0.3))
    if name == "drop":
        return (1.0, 0.0, min(1.0, local_t / 0.2))
    if name == "none":
        return (1.0, 0.0, 1.0)
    return (1.0, 0.0, min(1.0, local_t / 0.4))


def _apply_loop(name: str, t: float) -> tuple[float, float]:
    name = (name or "none").lower()
    if name == "float":
        return (1.0 + 0.012 * math.sin(t * 2.2), 0.012 * math.sin(t * 2.2))
    if name == "pulse":
        return (1.0 + 0.035 * math.sin(t * 4.0), 0.0)
    if name == "shake":
        return (1.0, 0.008 * math.sin(t * 27.0))
    return (1.0, 0.0)


def _wrap_text(draw: ImageDraw.ImageDraw, text: str, font, max_width: int) -> list[str]:
    words = str(text).split()
    lines: list[str] = []
    current = ""
    for word in words:
        candidate = f"{current} {word}".strip()
        if current and draw.textbbox((0, 0), candidate, font=font)[2] > max_width:
            lines.append(current)
            current = word
        else:
            current = candidate
    if current:
        lines.append(current)
    return lines


def _caption(image: Image.Image, text: str) -> None:
    text = str(text).strip()
    if not text:
        return
    overlay = Image.new("RGBA", image.size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)
    font = _font(max(30, image.width // 25))
    max_width = int(image.width * 0.84)
    lines = _wrap_text(draw, text, font, max_width)
    # Keep captions readable and concise; avoid an enormous block.
    lines = lines[:4]
    line_heights = [draw.textbbox((0, 0), line, font=font)[3] + 10 for line in lines]
    block_h = sum(line_heights) + 38
    box_w = int(image.width * 0.91)
    left = (image.width - box_w) // 2
    top = image.height - block_h - int(image.height * 0.065)
    draw.rounded_rectangle(
        (left, top, left + box_w, top + block_h),
        radius=26,
        fill=(7, 11, 20, 190),
        outline=(255, 255, 255, 45),
        width=2,
    )
    y = top + 18
    for line, line_h in zip(lines, line_heights):
        bbox = draw.textbbox((0, 0), line, font=font)
        x = (image.width - (bbox[2] - bbox[0])) // 2
        draw.text((x + 2, y + 3), line, font=font, fill=(0, 0, 0, 220))
        draw.text((x, y), line, font=font, fill=(255, 255, 255, 255))
        y += line_h
    image.paste(overlay, (0, 0), overlay)


class SVGAnimationRenderer:
    """A small deterministic 2D renderer driven by model-authored SVG and scene JSON."""

    def __init__(self, width: int = 1080, height: int = 1920, fps: int = 24):
        self.width = int(width)
        self.height = int(height)
        self.fps = int(fps)
        if self.width % 2 or self.height % 2:
            raise ValueError("H.264 output dimensions must be even numbers.")

    def render(self, project_root: str | Path) -> Path:
        try:
            import cairosvg
        except ImportError as exc:
            raise RuntimeError("Install cairosvg before rendering: pip install cairosvg") from exc

        root = Path(project_root).expanduser().resolve()
        story = json.loads((root / "story/final_story.json").read_text(encoding="utf-8"))
        storyboard = json.loads((root / "storyboard/storyboard.json").read_text(encoding="utf-8"))
        plan = json.loads((root / "production/production_plan.json").read_text(encoding="utf-8"))
        asset_data = json.loads((root / "assets/vector_assets.json").read_text(encoding="utf-8"))
        render_input_fingerprint = source_fingerprint(root)

        asset_images: dict[str, Image.Image] = {}
        for asset in asset_data.get("assets", []):
            svg = _safe_svg(asset["svg_markup"])
            png_bytes = cairosvg.svg2png(
                bytestring=svg.encode("utf-8"),
                output_width=700,
                output_height=700,
                unsafe=False,
            )
            asset_images[asset["asset_id"]] = Image.open(io.BytesIO(png_bytes)).convert("RGBA")

        plan_by_shot = {x.get("shot_id"): x for x in plan.get("shot_implementation", [])}
        narration = {x.get("segment_id"): x.get("text", "") for x in story.get("script", [])}
        shots = storyboard.get("shots", [])
        if not shots:
            raise ValueError("Storyboard has no shots.")

        renders_dir = root / "renders"
        renders_dir.mkdir(parents=True, exist_ok=True)
        output_path = renders_dir / "silent_video.mp4"
        ffmpeg = shutil.which("ffmpeg")
        if not ffmpeg:
            raise RuntimeError("FFmpeg was not found on PATH.")

        command = [
            ffmpeg, "-hide_banner", "-loglevel", "error", "-y",
            "-f", "rawvideo", "-pix_fmt", "rgb24",
            "-s", f"{self.width}x{self.height}", "-r", str(self.fps), "-i", "-",
            "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
            "-pix_fmt", "yuv420p", str(output_path),
        ]
        process = subprocess.Popen(command, stdin=subprocess.PIPE, stderr=subprocess.PIPE)
        frame_count = 0
        try:
            for shot in shots:
                shot_id = shot["shot_id"]
                shot_plan = plan_by_shot.get(shot_id, {})
                duration = max(0.2, float(shot["end_seconds"]) - float(shot["start_seconds"]))
                frame_total = max(1, int(round(duration * self.fps)))
                background = shot_plan.get("background", "#101827")
                caption_text = " ".join(
                    narration.get(segment_id, "")
                    for segment_id in shot.get("narration_segment_ids", [])
                ).strip()
                layers = shot_plan.get("layers", [])

                for frame_index in range(frame_total):
                    local_t = frame_index / self.fps
                    canvas = Image.new("RGBA", (self.width, self.height), background)
                    for layer in layers:
                        asset_id = layer.get("asset_id")
                        source = asset_images.get(asset_id)
                        if source is None:
                            raise FileNotFoundError(f"Scene {shot_id} references missing SVG asset: {asset_id}")
                        start_t = float(layer.get("start_seconds", 0.0))
                        end_t = float(layer.get("end_seconds", duration))
                        if local_t < start_t or local_t > end_t:
                            continue
                        enter = layer.get("entry_animation", "pop")
                        scale_in, dx_fraction, alpha_in = _animation_state(enter, local_t - start_t, duration)
                        loop_scale, loop_dx = _apply_loop(layer.get("ongoing_motion", "none"), local_t)
                        base_w = max(16, int(self.width * float(layer.get("width", 0.48))))
                        base_h = max(16, int(self.height * float(layer.get("height", 0.32))))
                        scale = max(0.02, float(layer.get("scale", 1.0)) * scale_in * loop_scale)
                        sprite = source.resize(
                            (max(1, int(base_w * scale)), max(1, int(base_h * scale))),
                            Image.Resampling.LANCZOS,
                        )
                        rotation = float(layer.get("rotation_degrees", 0.0))
                        if rotation:
                            sprite = sprite.rotate(rotation, resample=Image.Resampling.BICUBIC, expand=True)
                        if alpha_in < 1.0:
                            alpha = sprite.getchannel("A").point(lambda value: int(value * alpha_in))
                            sprite.putalpha(alpha)
                        x = self.width * float(layer.get("x", 0.5)) + self.width * (dx_fraction + loop_dx)
                        y = self.height * float(layer.get("y", 0.43))
                        canvas.alpha_composite(sprite, (int(x - sprite.width / 2), int(y - sprite.height / 2)))

                    frame = canvas.convert("RGB")
                    _caption(frame, caption_text)
                    if process.stdin is None:
                        raise RuntimeError("FFmpeg input pipe is unavailable.")
                    process.stdin.write(frame.tobytes())
                    frame_count += 1

            if process.stdin:
                process.stdin.close()
            stderr = process.stderr.read().decode("utf-8", errors="replace") if process.stderr else ""
            return_code = process.wait()
            if return_code != 0:
                raise RuntimeError(f"FFmpeg rendering failed ({return_code}): {stderr[-3000:]}")
        except Exception:
            if process.stdin and not process.stdin.closed:
                process.stdin.close()
            process.kill()
            process.wait()
            raise

        if not output_path.exists() or output_path.stat().st_size == 0:
            raise RuntimeError("FFmpeg completed without producing a video file.")

        (root / "logs/render_summary.json").write_text(
            json.dumps({
                "output": str(output_path),
                "width": self.width,
                "height": self.height,
                "fps": self.fps,
                "frames_written": frame_count,
                "duration_seconds": frame_count / self.fps,
                "technical_status": "rendered",
                "source_fingerprint": render_input_fingerprint,
            }, indent=2),
            encoding="utf-8",
        )
        return output_path
