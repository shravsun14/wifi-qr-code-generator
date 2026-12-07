# Wi-Fi QR Code Generator

A small command-line tool that creates a QR image for a Wi-Fi network. Scanning the image with a phone can prefill the network name, security type, and password.

## Requirements

Python 3.9 or newer. Install the packages with:

```bash
python3 -m pip install -r requirements.txt
```

## Run

```bash
python3 qrcodegen.py
```

Enter the Wi-Fi name and security type when prompted. Password entry is hidden. The generated file is `my_image.png` in the current folder.

## Privacy

The QR image contains the Wi-Fi network name and password. Share it only with people you intend to give network access to, and keep `my_image.png` out of GitHub. The program does not send the network details to a server.
