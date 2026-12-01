"""Speech-to-text transcription with OpenAI Whisper.

The model is loaded lazily and can be injected, so importing this module (and
testing the class) never downloads model weights.
"""

from __future__ import annotations

import os

DEFAULT_MODEL = "base"


class Transcriber:
    """Transcribe an audio file to plain text."""

    def __init__(self, model=None, model_name: str = DEFAULT_MODEL):
        self._model = model
        self.model_name = model_name

    def _load(self):
        if self._model is None:
            import whisper

            self._model = whisper.load_model(self.model_name)
        return self._model

    def transcribe(self, audio_path: str) -> str:
        """Return the transcription of ``audio_path``.

        Raises:
            ValueError: if ``audio_path`` is not a non-empty string.
            FileNotFoundError: if the file does not exist.
        """
        if not isinstance(audio_path, str) or not audio_path:
            raise ValueError("audio_path must be a non-empty string")
        if not os.path.isfile(audio_path):
            raise FileNotFoundError(audio_path)
        result = self._load().transcribe(audio_path)
        return result["text"].strip()
