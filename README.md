# coqui-tts-wrapper

## Contents
- [Русский](#русский)
- [English](#english)

## Русский

### О проекте
`coqui-tts-wrapper` - небольшой wrapper и CLI для Coqui TTS. Модели скачиваются автоматически средствами Coqui при первом запуске и сохраняются в стандартный cache.

Оригинальный проект: https://github.com/coqui-ai/TTS

### Структура
- `coqui_tts/` - Python-пакет, wrapper и CLI.
- `pyproject.toml` - зависимости и console script.

### Установка
```bash
cd /home/x13/VScodeProjects/tts/coqui-tts-wrapper
python -m pip install -e .
```

### CLI
```bash
python -m coqui_tts --text "Hello from Coqui" --out out.wav
```

После установки:

```bash
coqui-tts-wrapper --text "Hello from Coqui" --out out.wav
```

Выбор модели:

```bash
python -m coqui_tts --model tts_models/en/ljspeech/tacotron2-DDC --text "Hello" --out out.wav
```

Мультиязычная/voice-cloning модель:

```bash
python -m coqui_tts \
  --model tts_models/multilingual/multi-dataset/xtts_v2 \
  --language en \
  --speaker-wav speaker.wav \
  --text "Hello from XTTS" \
  --out xtts.wav
```

Список моделей:

```bash
python -m coqui_tts --list-models
```

### API
```python
from coqui_tts import CoquiTTSEngine

engine = CoquiTTSEngine(model_name="tts_models/en/ljspeech/tacotron2-DDC")
engine.synthesize_to_file("Hello from API", "out.wav")
```

## English

### About
`coqui-tts-wrapper` is a small wrapper and CLI wrapper for Coqui TTS. Models are downloaded automatically by Coqui on first use and stored in its normal cache.

Original project: https://github.com/coqui-ai/TTS

### Layout
- `coqui_tts/` - Python package, API, and CLI.
- `pyproject.toml` - dependencies and console script.

### Install
```bash
cd /home/x13/VScodeProjects/tts/coqui-tts-wrapper
python -m pip install -e .
```

### CLI
```bash
python -m coqui_tts --text "Hello from Coqui" --out out.wav
```

After installation:

```bash
coqui-tts-wrapper --text "Hello from Coqui" --out out.wav
```

Choose a model:

```bash
python -m coqui_tts --model tts_models/en/ljspeech/tacotron2-DDC --text "Hello" --out out.wav
```

Multilingual/voice-cloning model:

```bash
python -m coqui_tts \
  --model tts_models/multilingual/multi-dataset/xtts_v2 \
  --language en \
  --speaker-wav speaker.wav \
  --text "Hello from XTTS" \
  --out xtts.wav
```

List models:

```bash
python -m coqui_tts --list-models
```

### API
```python
from coqui_tts import CoquiTTSEngine

engine = CoquiTTSEngine(model_name="tts_models/en/ljspeech/tacotron2-DDC")
engine.synthesize_to_file("Hello from API", "out.wav")
```
