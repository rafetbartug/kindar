# Kindar

Kindar is a small e-reader built with a Raspberry Pi Zero 2 W and a Waveshare 7.5" e-ink display.

The goal is simple: open a book, turn pages, remember where you left off, and keep the software lightweight.

> This project is still under active development.

---

## Current Features

### Reader

- PDF support
- EPUB support
- CBZ manga support
- Resume from the last page
- Multiple render modes
- Automatic rendering while changing pages
- PNG render cache

### Display

- Terminal backend
- macOS preview backend
- Waveshare 7.5" V2 e-ink backend
- Clear + sleep on exit

### Input

- Terminal controls
- GPIO input abstraction
- Composite terminal + GPIO input
- Physical GPIO button support
- GPIO5 → Next page

### Reliability

- Crash-safe reading progress
- Atomic state saving
- Automatic recovery
- Render timing and memory logging

---

## Controls

### Main menu

| Key | Action |
|-----|--------|
| 1 | Continue reading |
| 2 | Manga |
| 3 | Books |
| 0 | Exit |

### Reader

| Key | Action |
|-----|--------|
| n | Next page |
| p | Previous page |
| m | Cycle render mode |
| r | Render using current mode |
| rf | Fitted render |
| r100 | 100 DPI |
| r150 | 150 DPI |
| r200 | 200 DPI |
| q | Save and quit |

---

## Running

Terminal

```bash
KINDAR_DISPLAY=terminal \
KINDAR_INPUT=terminal \
python3 main.py
```

E-ink

```bash
KINDAR_DISPLAY=eink \
KINDAR_INPUT=terminal \
python3 main.py
```

Terminal + GPIO

```bash
KINDAR_DISPLAY=eink \
KINDAR_INPUT=gpio \
python3 main.py
```

---

## Tests

Run all tests

```bash
python3 -m pytest -v
```

Manual GPIO test (Raspberry Pi only)

```bash
python3 -m tools.manual_gpio_button
```

---

## Hardware

- Raspberry Pi Zero 2 W
- Waveshare 7.5" V2 e-ink display
- Tactile push button

---

## Project Structure

```
kindar/
├── core/
├── display/
├── library/
├── storage/
├── tests/
├── tools/
├── ui/
├── cache/
├── logs/
└── state/
```

---

## Author

Rafet Bartuğ