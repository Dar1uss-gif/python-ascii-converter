# ASCII Art Converter

A lightweight Python CLI utility for converting static images and animated GIFs into ASCII art directly in your terminal.

## Features

* **Image Conversion:** Converts any image format supported by Pillow (`.png`, `.jpg`, `.webp`, etc.) into character-based ASCII art.
* **Terminal GIF Playback:** Splits animated GIFs into frames and plays them in a continuous loop using original frame delays (`duration`) and smooth screen updates via ANSI escape sequences.
* **Aspect Ratio Correction:** Automatically scales the output height by a factor of `0.5` to compensate for vertical character stretching in terminal fonts.
* **Custom Resolution:** Easily control the level of detail by specifying the desired output width in characters.

## Installation & Setup

This project is managed with **[uv](https://docs.astral.sh/uv/)**, an ultra-fast Python package and project manager.

1. **Clone the repository:**
   ```bash
   git clone https://github.com/Dar1uss-gif/python-ascii-converter
   cd python-ascii-converter
   ```
2. **Sync dependencies and environment:**
   `uv` will automatically install the required Python version (from .`python-version`) and sync Pillow (from `uv.lock`):
   ```bash
   uv sync
   ```

## Usage
Run the tool via `uv run` by passing the path to your image file and the desired character width:
```bash
uv run src/ascii/main.py <path_to_image> <width>
```
(*Alternatively, you can manually activate the* `.venv` *virtual environment and run* `python main.py ...`).

## Examples

- **Convert a static image with a width of 80 characters:**
    ```bash
    uv run main.py photo.jpg 80
    ```
- **Play an animated GIF with a width of 60 characters:**
    ```bash
    uv run main.py animation.gif 60
    ```
    *Press* `Ctrl + C ` *to stop the GIF animation — the program will exit gracefully and restore cursor visibility.*

## Project Structure

```text
python-ascii-convertor/
├── src/
│   └── ascii/
│       ├── main.py            # Entry point: CLI argument parsing, file validation, and mode selection
│       ├── convert_image.py   # Grayscale pixel conversion and ASCII character mapping logic
│       └── convert_gif.py     # GIF frame extraction and terminal animation loop
├── .python-version            # Pinned Python interpreter version
├── LICENSE                    # Project license
├── pyproject.toml             # Project metadata and dependencies
├── README.md                  # Project documentation
└── uv.lock                    # Locked dependency versions for reproducible environments
```

## How It Works
1. The input image is converted to grayscale (`L` mode).
2. It is resized to match the target width while adjusting the height for terminal character proportions.
Each pixel's brightness (`0–255`) is mapped to a density ramp of ASCII characters:
    ```text
    @#S08Xx+=-;:,.
    ```

## Roadmap / Future Improvements
- Add an `--output` / `-o` flag to export the generated ASCII art to a `.txt` file.
- Support multiple character ramps (e.g., inverted palettes for light terminal themes).
- Migrate CLI argument parsing to Python's built-in `argparse` module.