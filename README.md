# coqui-tts-wrapper

## Contents
- [Русский](#русский)
- [English](#english)

## Русский

### О проекте
`coqui-tts-wrapper` - небольшой wrapper и CLI для Coqui TTS. Модели скачиваются автоматически средствами Coqui при первом запуске и сохраняются в стандартный cache.

Оригинальный проект: https://github.com/coqui-ai/TTS

Оригинальный репозиторий `coqui-ai/TTS` уже содержит богатый API и CLI для синтеза речи. Данный проект представляет собой минимальную обертку (wrapper), дублирующую часть этого функционала. Главный и, по сути, единственный смысл существования этого проекта — это предоставление удобной структуры для сборки автономного исполняемого файла через PyInstaller для тех пользователей, у которых не установлен Python.

### Структура
- `coqui_tts/` - Python-пакет, wrapper и CLI.
- `pyproject.toml` - зависимости и console script.

### Установка
```bash
cd /home/x13/VScodeProjects/tts/coqui-tts-wrapper
python -m pip install -e .
```

### Сборка
Сборка Python-пакета:

```bash
cd /home/x13/VScodeProjects/tts/coqui-tts-wrapper
python -m pip install build
python -m build
```

Сборка одного исполняемого файла через PyInstaller:

```bash
cd /home/x13/VScodeProjects/tts/coqui-tts-wrapper
python -m pip install pyinstaller
python -m PyInstaller --clean --onefile --name coqui-tts-wrapper --collect-all TTS coqui_tts/__main__.py
```

На Linux результат будет в `dist/coqui-tts-wrapper`, на Windows - в `dist\coqui-tts-wrapper.exe`.
Модели Coqui не встраиваются в файл программы: они автоматически скачиваются при первом запуске.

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

The original `coqui-ai/TTS` repository already provides a rich API and CLI for speech synthesis. This project is a minimal wrapper that duplicates some of this functionality. The main, and essentially only, reason for this project's existence is to provide a convenient structure for building a standalone executable file via PyInstaller for end-users who do not have a Python environment set up.

### Layout
- `coqui_tts/` - Python package, API, and CLI.
- `pyproject.toml` - dependencies and console script.

### Install
```bash
cd /home/x13/VScodeProjects/tts/coqui-tts-wrapper
python -m pip install -e .
```

### Build
Build the Python package:

```bash
cd /home/x13/VScodeProjects/tts/coqui-tts-wrapper
python -m pip install build
python -m build
```

Build a single executable with PyInstaller:

```bash
cd /home/x13/VScodeProjects/tts/coqui-tts-wrapper
python -m pip install pyinstaller
python -m PyInstaller --clean --onefile --name coqui-tts-wrapper --collect-all TTS coqui_tts/__main__.py
```

On Linux the result is `dist/coqui-tts-wrapper`; on Windows it is `dist\coqui-tts-wrapper.exe`.
Coqui models are not bundled into the executable: they are downloaded automatically on first use.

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
