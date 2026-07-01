# import qrcode as qr
# from PIL import Image 
# img = qr.make('https://www.youtube.com/@tell-AI-number01')
# img.save('tell-AI.png')

import qrcode 
from PIL import Image 
qr = qrcode.QRCode(version=1, box_size=10, border=5 , error_correction = qrcode.constants.ERROR_CORRECT_H)
qr.add_data("gauravpic.jpg")
qr.make(fit=True)
img = qr.make_image(fill_color='orange', back_color='white')
img.save('tell-AI.png')





# import qrcode
# from PIL import Image

# qr = qrcode.QRCode(
#     version=1,
#     box_size=10,
#     border=5,
#     error_correction=qrcode.constants.ERROR_CORRECT_H
# )

# qr.add_data('https://www.youtube.com/@tell-AI-number01')
# qr.make(fit=True)

# img = qr.make_image(fill_color='red', back_color='white')
# img.save('tell-AI.png')