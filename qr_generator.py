"""AI QR Code Generator.

Command-line tool that turns a URL (or any text) into a QR code image
using the ``qrcode`` library.

Course : MSCS-633-M50 Advance Artificial Intelligence
Author : Samrat Kafle
Company: Biox Systems
"""

import argparse
import sys

import qrcode


def generate_qr_code(data, output_path="qr_code.png", show=False):
    """Generate a QR code for ``data`` and save it to ``output_path``.

    Args:
        data (str): The URL or text to encode in the QR code.
        output_path (str): Where to write the PNG image.
        show (bool): If True, also open the image in the default viewer.

    Returns:
        str: The path to the saved image.

    Raises:
        ValueError: If ``data`` is empty or only whitespace.
    """
    if not data or not data.strip():
        raise ValueError("Cannot generate a QR code from empty input.")

    # ERROR_CORRECT_H recovers about 30% of the code if it gets damaged or
    # partly covered. box_size is pixels per module; border is the quiet
    # zone width in modules (4 is the minimum the QR spec requires).
    qr = qrcode.QRCode(
        version=None,  # auto-size to fit the data
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=10,
        border=4,
    )
    qr.add_data(data.strip())
    qr.make(fit=True)

    image = qr.make_image(fill_color="black", back_color="white")
    image.save(output_path)

    if show:
        image.show()  # open the saved image in the OS viewer
    return output_path


def main():
    """Read the URL from the command line or a prompt, then build the code."""
    parser = argparse.ArgumentParser(
        description="Generate a QR code from a URL or text.",
    )
    parser.add_argument(
        "url",
        nargs="?",
        help="URL to encode. If omitted, you are prompted for it.",
    )
    parser.add_argument(
        "-o",
        "--output",
        default="qr_code.png",
        help="Output PNG file name (default: qr_code.png).",
    )
    parser.add_argument(
        "-s",
        "--show",
        action="store_true",
        help="Open the QR image after saving it.",
    )
    args = parser.parse_args()

    # Accept the URL from the command line, or ask for it interactively.
    url = args.url if args.url else input("Enter a URL: ")

    try:
        saved_path = generate_qr_code(url, args.output, args.show)
    except ValueError as error:
        print("Error: " + str(error), file=sys.stderr)
        sys.exit(1)

    print("QR code saved to " + saved_path)


if __name__ == "__main__":
    main()
