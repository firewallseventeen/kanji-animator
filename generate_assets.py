from PIL import Image, ImageDraw, ImageFont, ImageFilter
import random

def create_hanko(size, text="書", is_og=False):
    # Colors
    hanko_red = (215, 38, 30)  # Vermilion
    white = (255, 255, 255)
    
    # Create image
    if is_og:
        img_w, img_h = 1200, 630
        img = Image.new('RGB', (img_w, img_h), white)
        draw = ImageDraw.Draw(img)
        # Background is white for OG image
        canvas = img
    else:
        img_w, img_h = size, size
        img = Image.new('RGBA', (img_w, img_h), (255, 255, 255, 0))
        draw = ImageDraw.Draw(img)
        canvas = img

    # Hanko dimensions
    hanko_size = int(img_h * 0.8) if is_og else int(size * 0.9)
    x0 = (img_w - hanko_size) // 2
    y0 = (img_h - hanko_size) // 2
    x1, y1 = x0 + hanko_size, y0 + hanko_size
    
    # Draw red square with rounded corners
    radius = hanko_size // 10
    draw.rounded_rectangle([x0, y0, x1, y1], radius=radius, fill=hanko_red)
    
    # Inner border (optional, makes it look more like a stamp)
    border_w = hanko_size // 20
    draw.rounded_rectangle([x0 + border_w, y0 + border_w, x1 - border_w, y1 - border_w], 
                          radius=radius, outline=white, width=border_w//2)

    # Load font
    try:
        # Use TakaoMincho for a traditional look
        font_path = "/usr/share/fonts/truetype/takao-mincho/TakaoMincho.ttf"
        font_size = int(hanko_size * 0.6)
        font = ImageFont.truetype(font_path, font_size)
    except:
        font = ImageFont.load_default()

    # Draw Text
    left, top, right, bottom = draw.textbbox((0, 0), text, font=font)
    text_w = right - left
    text_h = bottom - top
    text_x = x0 + (hanko_size - text_w) // 2
    text_y = y0 + (hanko_size - text_h) // 2 - (text_h // 10) # Adjust vertical
    
    draw.text((text_x, text_y), text, fill=white, font=font)

    # Add "stamp" texture (distress)
    # This creates tiny white dots/scratches to simulate ink unevenness
    distress_draw = ImageDraw.Draw(img)
    for _ in range(int(hanko_size * 5)):
        dx = random.randint(x0, x1)
        dy = random.randint(y0, y1)
        # Only distress if it's over the red part
        if img.getpixel((dx, dy))[:3] == hanko_red:
            size_d = random.randint(1, 2)
            distress_draw.point((dx, dy), fill=white if random.random() > 0.5 else hanko_red)

    return img

# Generate Favicon (PNG)
favicon = create_hanko(256)
favicon.save("favicon.png")

# Generate OG Image (JPG)
og_image = create_hanko(256, is_og=True)
og_image.save("og-image.jpg", quality=95)

print("Assets generated: favicon.png, og-image.jpg")
