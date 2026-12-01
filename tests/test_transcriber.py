"""Tests for :class:`speech_text_app.transcriber.Transcriber` (no model download)."""

import pytest

from speech_text_app.transcriber import Transcriber


class FakeWhisper:
    def __init__(self, text="  hello world  "):
        self.text = text
        self.paths = []

    def transcribe(self, audio_path):
        self.paths.append(audio_path)
        return {"text": self.text}


def test_transcribe_returns_stripped_text(tmp_path):
    audio = tmp_path / "clip.wav"
    audio.write_bytes(b"fake")
    fake = FakeWhisper()
    assert Transcriber(model=fake).transcribe(str(audio)) == "hello world"
    assert fake.paths == [str(audio)]


def test_missing_file_raises(tmp_path):
    with pytest.raises(FileNotFoundError):
        Transcriber(model=FakeWhisper()).transcribe(str(tmp_path / "nope.wav"))


@pytest.mark.parametrize("bad", ["", None])
def test_invalid_path_is_rejected(bad):
    with pytest.raises(ValueError):
        Transcriber(model=FakeWhisper()).transcribe(bad)


def test_construction_is_lazy():
    assert Transcriber()._model is None
