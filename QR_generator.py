import qrcode
from PIL import Image

#Input your adress
data = input("Input your adress: ")

#Creating a QR code with a larger version and high error correction
qr = qrcode.QRCode(
    version=2,  
    error_correction=qrcode.constants.ERROR_CORRECT_H,  # Maximum correction 30%
    box_size=13,
    border=5
)
qr.add_data(data)
qr.make(fit=True)

# 3. Generating a QR code image
img = qr.make_image(fill_color="black", back_color="white").convert('RGB')

# 4.Uploading the logo 
logo = Image.open("logo.png")  

# 5. 
qr_width, qr_height = img.size
logo_size = qr_width // 5
logo = logo.resize((logo_size, logo_size), Image.Resampling.LANCZOS)

# 6. Calculate position (to center)
logo_pos = (
    (qr_width - logo_size) // 2,
    (qr_height - logo_size) // 2
)

# 7. Input your logo
img.paste(logo, logo_pos)

# 8. Save result
img.save("qr_with_logo.png", quality=95)
img.show()

print("✅ QR-code ready")
