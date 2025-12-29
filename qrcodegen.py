import qrcode
import time
from colorama import init, Fore, Back, Style

init(autoreset=True)

debug_mode = (input('Enable debug mode? (y/n): ')).lower()
if debug_mode == 'y' or debug_mode == 'yes':
    debug_mode = True

def collect_details():
    security_types = ['WPA', 'WEP', 'NOPASS']
    print(Fore.RESET)
    while True:
        wpa_input = input('Enter the security type (WPA, WEP or nopass).\nWPA2 and WPA3 can be typed as WPA.\nIf left empty, the default of WPA will be used: ')
        if wpa_input == '':
            wpa_final = 'WPA'
            break
        wpa_check = wpa_input.upper()
        if wpa_check in security_types:
            wpa_final = wpa_check
            break
        else:
            print(Fore.RED + wpa_input, 'is not a valid security type, please try again.')
    if wpa_final == 'NOPASS':
        pwd = ''
        wpa_final = 'nopass'
    else:
        pwd = input('Enter the password: ')
    return wpa_final, pwd

ssid = input('Enter the Wi-Fi name/SSID: ')

wpa_final, pwd = collect_details()

qr_data = ('WIFI:T:' + wpa_final + ';S:' + ssid + ';P:' + pwd + ';;')

if debug_mode == True:
    print(qr_data)

qr = qrcode.QRCode(version=1, box_size=10, border=5)

qr.add_data(qr_data)
qr.make(fit=True)

img = qr.make_image(fill_color='black', back_color='white')

img.save('my_image.png')
print(Fore.GREEN + 'Success! Saved as my_image.png')