"""Generate a QR image that can share a Wi-Fi network with a phone."""

from getpass import getpass
import re

import qrcode
from colorama import Fore, init

OUTPUT_FILE = "my_image.png"
SECURITY_TYPES = {"WPA": "WPA", "WEP": "WEP", "NOPASS": "nopass"}


def escape_wifi_value(value: str) -> str:
    """Escape characters reserved by the Wi-Fi QR payload format."""
    return re.sub(r"([\\;,:])", r"\\\1", value)


def collect_details() -> tuple[str, str]:
    while True:
        choice = input("Security (WPA, WEP, or nopass; Enter for WPA): ").strip().upper() or "WPA"
        if choice in SECURITY_TYPES:
            break
        print(Fore.RED + "Choose WPA, WEP, or nopass.")

    security = SECURITY_TYPES[choice]
    password = "" if security == "nopass" else getpass("Wi-Fi password (input is hidden): ")
    return security, password


def main() -> None:
    init(autoreset=True)
    ssid = input("Wi-Fi name (SSID): ")
    if not ssid:
        raise SystemExit("The Wi-Fi name cannot be empty.")

    security, password = collect_details()
    payload = (
        f"WIFI:T:{security};S:{escape_wifi_value(ssid)};"
        f"P:{escape_wifi_value(password)};;"
    )
    debug = input("Show a redacted payload summary? (y/N): ").strip().lower() in {"y", "yes"}
    if debug:
        print(f"Network: {ssid}\nSecurity: {security}\nPassword: [hidden]")

    qr = qrcode.QRCode(version=1, box_size=10, border=5)
    qr.add_data(payload)
    qr.make(fit=True)
    qr.make_image(fill_color="black", back_color="white").save(OUTPUT_FILE)
    print(Fore.GREEN + f"QR image saved as {OUTPUT_FILE}. Treat it like a Wi-Fi password.")


if __name__ == "__main__":
    main()
