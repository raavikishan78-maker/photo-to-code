from PIL import Image, ImageDraw, ImageEnhance, ImageFont,ImageOps
def color_ascii(photo, output, w=135, color=False):
    CHARS = " .:-=+*#%@"
    cut = ImageOps.exif_transpose(Image.open(photo))
    img = Image.new("RGB", cut.size, "black")
    img.paste(cut)
    h = max(1, int(img.height / img.width * w * 8 / 14))
    img = img.resize((w, h))
    img = ImageEnhance.Brightness(img).enhance(1.8)
    gray = img.convert("L")

    try:
        font = ImageFont.truetype("DejaVuSansMono.ttf", 14)
    except OSError:
        font = ImageFont.load_default(size=14)
    out = Image.new("RGB", (w * 8, h * 14),"black")
    draw = ImageDraw.Draw(out)
    for y in range(h):
        for x in range(w):
            b = gray.getpixel((x, y))
            rgb = img.getpixel((x, y))if color else (255, 255, 255)
            c = CHARS[b * (len(CHARS)-1) // 255]
            draw.text((x * 8, y * 14), c, fill=rgb, font=font)
    out.save(output)
    return output

if __name__ == "__main__":
    print(color_ascii("raviphoto.jpeg", "outputs/color_ascii.png", color=False))