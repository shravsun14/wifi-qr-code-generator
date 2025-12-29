# Wi-Fi QR Code Generator

A Python command-line tool that generates scannable QR codes for WiFi networks. Use this tool to instantly share your WiFi credentials with guests - no more spelling out long, complicated passwords. 

**Features:**
 - Robust Input Validation: Prevents errors by validating security types (WPA, WEP, nopass) and handling default cases.
 - User-Friendly Interface: Uses color-coded terminal output (via colorama) to guide the user and highlight errors.
 - Data Normalisation: Automatically handles case sensitivity (e.g., converts wep to WEP) and maps WPA2/WPA3 inputs to the standard WPA format.
 - Debug Mode: Optional developer flag to inspect the raw data string before generation.
 - Privacy: Runs entirely locally on your machine. No data is sent to the cloud.

**Languages and Libraries Used:**
 - Python 3
 - qrcode (QR code generation)
 - Pillow (Image processing)
 - Colorama (Terminal UI colors)

**To use, follow the on-screen prompts:**
 - Debug Mode: Type y to see raw data, or n for normal mode.
 - SSID: Enter your WiFi network name.
 - Security: Enter WPA, WEP, or nopass. (Press Enter to default to WPA).
 - Password: Enter your WiFi password (hidden for open networks).
 - Scan & Connect: The script will generate a file named wifi_card.png in the same directory. Open it and scan it with your phone's camera to connect.

**Code Structure Features:**
 - Modular Design: The logic is separated into a function, making the code reusable and easier to test.
 - Scope Management: Avoids `global` by using `return` to pass data between functions and the main execution block.
 - Defensive Programming: The input loop uses `while True` to trap invalid inputs, ensuring the program never crashes due to user typos.

**Future Improvements:**
 - Add a GUI (Graphical User Interface) using tkinter.
 - Allow users to customize the QR code color (e.g., Blue or Red).
 - Add exception handling for file saving errors (e.g., permission denied).
