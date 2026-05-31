# AI QR Code Generator

A small Python command-line application that generates a QR code image from a
URL (or any text). Built for Hands-On Assignment 2 in MSCS-633 Advance
Artificial Intelligence at the University of the Cumberlands (Biox Systems).

## Features

- Encodes any URL or text into a scannable QR code saved as a PNG.
- High error correction (`ERROR_CORRECT_H`, ~30% recovery if the code is damaged).
- Reads the URL from a command-line argument or an interactive prompt.
- Optional `--show` flag to open the image in the default viewer after saving.

## Requirements

- Python 3.8 or newer
- [`qrcode`](https://pypi.org/project/qrcode/) with the Pillow image backend

Install the dependency from the manifest:

```bash
pip install -r requirements.txt
```

## Usage

```bash
# Pass the URL directly
python qr_generator.py https://www.bioxsystems.com/

# Or run with no argument and type the URL when prompted
python qr_generator.py

# Choose an output file name and open the image after saving
python qr_generator.py https://www.bioxsystems.com/ -o biox_qr.png --show
```

By default the QR code is written to `qr_code.png`.

## Example output

This QR code encodes <https://www.bioxsystems.com/>:

![QR code for the Biox Systems website](qr_code.png)

## Project structure

```
qr-code-generator/
├── qr_generator.py     # the application
├── requirements.txt    # manifest / dependencies
├── qr_code.png         # sample output
└── README.md
```

## Author

Samrat Kafle — Biox Systems
