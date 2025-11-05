import qrcode as qr
image=qr.make("https://www.youtube.com/results?search_query=pandas+library+python")
image.save("Pandas module videos.png")