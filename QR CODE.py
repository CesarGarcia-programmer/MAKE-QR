import qrcode

def crear_qr(texto, out="qr.png"):
    qr = qrcode.QRCode(box_size=10, border=4)
    qr.add_data(texto)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")
    img.save(out)
    print("QR guardado en", out)

if __name__ == "__main__":
    crear_qr("https://youtu.be/dQw4w9WgXcQ?si=oZ_fEYgTDrfHctK8", "PRUEBAME.png")