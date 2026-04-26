from __future__ import annotations

from pathlib import Path
from typing import Optional


DEFAULT_MODEL = "tts_models/en/ljspeech/tacotron2-DDC"


class CoquiTTSEngine:
    """Thin API wrapper around Coqui TTS with automatic model download."""

    def __init__(
        self,
        model_name: str = DEFAULT_MODEL,
        device: Optional[str] = None,
        progress_bar: bool = True,
    ):
        from TTS.api import TTS

        self.model_name = model_name
        self.device = self._resolve_device(device)
        self.tts = TTS(model_name=model_name, progress_bar=progress_bar)

        if self.device and hasattr(self.tts, "to"):
            self.tts.to(self.device)

    @staticmethod
    def _resolve_device(device: Optional[str]) -> Optional[str]:
        if not device or device == "auto":
            try:
                import torch

                return "cuda" if torch.cuda.is_available() else "cpu"
            except Exception:
                return None
        return device

    @staticmethod
    def list_models() -> list[str]:
        from TTS.api import TTS

        models = TTS().list_models()
        if hasattr(models, "list_models"):
            return list(models.list_models())
        return list(models)

    def synthesize_to_file(
        self,
        text: str,
        out_path: str | Path,
        speaker: Optional[str] = None,
        language: Optional[str] = None,
        speaker_wav: Optional[str | Path] = None,
        split_sentences: bool = True,
    ) -> Path:
        out = Path(out_path)
        out.parent.mkdir(parents=True, exist_ok=True)

        kwargs = {
            "text": text,
            "file_path": str(out),
            "split_sentences": split_sentences,
        }
        if speaker:
            kwargs["speaker"] = speaker
        if language:
            kwargs["language"] = language
        if speaker_wav:
            kwargs["speaker_wav"] = str(speaker_wav)

        self.tts.tts_to_file(**kwargs)
        return out
