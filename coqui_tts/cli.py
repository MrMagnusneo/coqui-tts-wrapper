import argparse
import sys

from .engine import CoquiTTSEngine, DEFAULT_MODEL


def _read_text(args: argparse.Namespace) -> str:
    if args.text:
        return args.text
    if args.phrase:
        return " ".join(args.phrase)
    return sys.stdin.read().strip()


def main() -> int:
    parser = argparse.ArgumentParser(description="Coqui TTS CLI")
    parser.add_argument("phrase", nargs="*", help="Text to synthesize. If omitted, stdin is read.")
    parser.add_argument("--text", help="Text to synthesize. Overrides positional text.")
    parser.add_argument("--out", default="coqui.wav", help="Output WAV path")
    parser.add_argument("--model", default=DEFAULT_MODEL, help="Coqui model name")
    parser.add_argument("--speaker", help="Speaker name for multi-speaker models")
    parser.add_argument("--language", help="Language code for multilingual models")
    parser.add_argument("--speaker-wav", help="Reference speaker WAV for voice cloning models")
    parser.add_argument("--device", choices=["auto", "cpu", "cuda"], default="auto")
    parser.add_argument("--no-split-sentences", action="store_true")
    parser.add_argument("--no-progress", action="store_true")
    parser.add_argument("--list-models", action="store_true", help="Print available Coqui models and exit")
    args = parser.parse_args()

    if args.list_models:
        for model in CoquiTTSEngine.list_models():
            print(model)
        return 0

    text = _read_text(args)
    if not text:
        parser.error("No input text provided")

    engine = CoquiTTSEngine(
        model_name=args.model,
        device=args.device,
        progress_bar=not args.no_progress,
    )
    out = engine.synthesize_to_file(
        text=text,
        out_path=args.out,
        speaker=args.speaker,
        language=args.language,
        speaker_wav=args.speaker_wav,
        split_sentences=not args.no_split_sentences,
    )
    print(f"WAV saved to {out}")
    return 0
