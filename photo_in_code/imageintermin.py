from PIL import Image, ImageOps
def terminal_ascii(photo, w = 80, color=False):
    CHAR = " .:-=+*#%@"
    img = ImageOps.exif_transpose(Image.open(photo)).convert("RGB")

    h = max(1, int(img.height / img.width * w * 0.5))
    img = img.resize((w, h))
    gray = img.convert("L")

    result = ""

    for y in range(h):
        line = ""
        for x in range(w):
            b = gray.getpixel((x,y))
            c = CHAR[b * (len(CHAR)-1) // 255]

            if color:
                r,g,b = img.getpixel((x,y))
                line += f"\033[38;2;{r};{g};{b}m{c}\033[0m"
            else:
                line += c
        result += line+ '\n'

    return result

if __name__ == "__main__":
    print(terminal_ascii("raviphoto.jpeg", color=False))







# from PIL import Image, ImageOps
# def terminal_ascii(photo, w = 80, color=False):
#     CHAR = " .:-=+*#%@"
#     img = ImageOps.exif_transpose(Image.open(photo)).convert("RGB")

#     h = max(1, int(img.height / img.width * w * 0.5))
#     img = img.resize((w, h))
#     gray = img.convert("L")

#     result = ""

#     for y in range(h):
#         line = ""
#         for x in range(w):
#             b = gray.getpixel((x,y))
#             c = CHAR[b * (len(CHAR)-1) // 255]
#             line += c
#         result += line+ '\n'

#     return result

# if __name__ == "__main__":
#     print(terminal_ascii("raviphoto.jpeg"))