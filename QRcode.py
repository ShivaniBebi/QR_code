# import qrcode as qr
# img=qr.make("https://1drv.ms/i/c/4330c03996c9fd04/EcDXfIyr-tJPnjLrqihKbu0BLj7NawlY_UstfhknV7EciQ?e=DenqKe")
# img.save("kaya_youtube.png")
 
import qrcode 
from PIL import Image
qr=qrcode.QRCode(version=1,
error_correction=qrcode.constants.ERROR_CORRECT_H,
box_size=10,border=4,)
qr.add_data("https://1drv.ms/i/c/4330c03996c9fd04/EeVp8dPDj-tMlTLXY-lGPisBIOJ1lwwSPqauWVD6F06h7A?e=p0nxZd")
qr.make(fit=True)
img=qr.make_image(fill_color="blue",back_color="yellow")
img.save("Haldi_photo.png")
 
 
 