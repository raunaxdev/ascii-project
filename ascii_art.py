import time
from PIL import Image

CHARS = "@%#*+=-:. "
img = Image.open("photo.jpg")

w = 60
h = int(img.height / img.width * w * 0.55)


img = img.resize((w, h)).convert("L")

print("\n")
for y in range(h):
    row = ""
    for x in range(w):
        
        b = img.getpixel((x, y))
        
        row += CHARS[b * 9 // 255]
    print(row)
    
    time.sleep(0.05)