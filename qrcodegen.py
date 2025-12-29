import qrcode

# WPA Check
def check_wpa(wpa_input):
    global wpa_types
    wpa_types = ['WPA', 'WEP', 'NOPASS']
    global wpa_check
    wpa_check = wpa_input.upper()
    global pwd
    if wpa_check not in wpa_types and wpa_check != '':
        wpa_input = str(input('Please enter a valid security type (WPA, WEP, or nopass for no security.\nIf you are not sure, leave it blank and WPA will be used: '))
        check_wpa(wpa_input)
    elif wpa_check == '':
        wpa_check = str('WPA')
    elif wpa_check == 'NOPASS':
        pwd = ''
    else:
        pwd = str(input('Enter the password for which you would like to generate the QR Code for: '))
    return pwd

ssid = str(input('Enter the SSID for which you would like to generate the QR Code for: '))
wpa_input = str(input('If you know, enter the security level of the Wi-Fi Network (WPA, WEP, or nopass for no security). If not, the default setting (WPA) will be used. '))
check_wpa(wpa_input) # Pwd is also asked inside the function if needed

if wpa_check == 'NOPASS':
    wpa_check = 'nopass'

qr_data = ('WIFI:T:' + wpa_check + ';S:' + ssid + ';P:' + pwd + ';;')

print(qr_data) # Debug

qr = qrcode.QRCode(version=1, box_size=10, border=5)

# 2. Add the data (The secret string)
qr.add_data(qr_data)
qr.make(fit=True)

# 3. Create an image from the QR code
img = qr.make_image(fill_color="black", back_color="white")

# 4. Save the image to your computer

img.save("my_image.png")