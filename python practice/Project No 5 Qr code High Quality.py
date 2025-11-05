import qrcode
from PIL import Image
qr=qrcode.QRCode(version=1,
                 error_correction=qrcode.constants.ERROR_CORRECT_H,
                 border=5,box_size=10)
qr.add_data("https://www.youtube.com/results?search_query=pandas+library+python")
qr.make(fit=True)

img=qr.make_image(fill_colour="blue",back_colour="red")
img.save("HIgh level Qr code.png")