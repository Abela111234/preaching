from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any

import numpy as np
import soundfile as sf


class KokoroNarrator:
    """Local English narration using the open-weight Kokoro-82M TTS model."""

    def __init__(self, voice: str = "af_heart", device: str = "cpu", speed: float = 1.0):
        self.voice = voice
        self.device = device
        self.speed = float(speed)
        self.pipeline = None

    def load(self) -> "KokoroNarrator":
        try:
            from kokoro import KPipeline
        except ImportError as exc:
            raise RuntimeError(
                "Install Kokoro narration dependencies: pip install 'kokoro>=0.9.4' soundfile"
            ) from exc
        self.pipeline = KPipeline(lang_code="a", repo_id="hexgrad/Kokoro-82M", device=self.device)
        return self

    def synthesize(self, script_segments: list[dict[str, Any]], output_dir: str | Path) -> Path:
        if self.pipeline is None:
            self.load()
        target = Path(output_dir).expanduser().resolve()
        target.mkdir(parents=True, exist_ok=True)
        combined: list[np.ndarray] = []
        sample_rate = 24000
        segment_records = []

        for index, segment in enumerate(script_segments):
            text = str(segment.get("text", "")).strip()
            if not text:
                continue
            segment_id = str(segment.get("segment_id", f"segment_{index + 1}"))
            chunks = []
            for _, _, audio in self.pipeline(text, voice=self.voice, speed=self.speed):
                if hasattr(audio, "detach"):
                    audio = audio.detach().cpu().numpy()
                chunks.append(np.asarray(audio, dtype=np.float32).reshape(-1))
            if not chunks:
                continue
            audio_segment = np.concatenate(chunks)
            segment_path = target / f"{segment_id}.wav"
            sf.write(segment_path, audio_segment, sample_rate)
            combined.append(audio_segment)
            combined.append(np.zeros(int(sample_rate * 0.12), dtype=np.float32))
            segment_records.append({
                "segment_id": segment_id,
                "text": text,
                "file": str(segment_path),
                "duration_seconds": len(audio_segment) / sample_rate,
            })

        if not combined:
            raise ValueError("No narration segments produced audio.")
        script_fingerprint = hashlib.sha256(
            json.dumps(script_segments, ensure_ascii=False, sort_keys=True).encode("utf-8")
        ).hexdigest()
        final_audio = np.concatenate(combined)
        output_path = target / "narration.wav"
        sf.write(output_path, final_audio, sample_rate)
        (target / "narration_manifest.json").write_text(
            json.dumps({
                "model": "hexgrad/Kokoro-82M",
                "voice": self.voice,
                "script_sha256": script_fingerprint,
                "language": "American English",
                "sample_rate": sample_rate,
                "segments": segment_records,
                "output": str(output_path),
            }, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )
        return output_path
