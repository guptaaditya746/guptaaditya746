"""Rebuild the pixel evaluation monitor with Pillow."""
from PIL import Image, ImageDraw

frames = []
for stage in range(5):
    image = Image.new("P", (24, 20))
    image.putpalette(bytes.fromhex("000000 8196c7 17233f 314368 58dfff 6cf5ba"))
    draw = ImageDraw.Draw(image)
    draw.rectangle((10, 15, 13, 17), 1)
    draw.rectangle((6, 18, 17, 18), 1)
    draw.rectangle((1, 2, 22, 14), 1)
    draw.rectangle((2, 1, 21, 15), 1)
    draw.rectangle((3, 3, 20, 13), 2)
    if stage < 4:
        for i in range(3):
            x = 5 + i * 5
            draw.rectangle((x, 7, x + 2, 9), 4 if i < stage else 3)
    else:
        for i, y in enumerate([8, 9, 10, 10, 9, 8, 7, 6, 5, 4]):
            draw.rectangle((7+i, y, 8+i, y+1), 5)
    frames.append(image.resize((96, 80), Image.Resampling.NEAREST))
frames[0].save("assets/eval.gif", save_all=True, append_images=frames[1:],
               duration=[400, 320, 320, 420, 1600], loop=0, transparency=0,
               optimize=True, disposal=2)
