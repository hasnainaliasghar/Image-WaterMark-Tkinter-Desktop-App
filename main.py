from PIL import Image, ImageDraw, ImageFont


def addWatermark(image_path):
    watermark_text = "University Of Lahore"

    # Open image
    image = Image.open(image_path).convert('RGBA')

    # Create text layer
    text_layer = Image.new("RGBA", image.size, (255, 255, 255, 0))

    # Set font size relative to image width
    font_size = 80  # 5% of image width
    font = ImageFont.truetype("arial.ttf", font_size)
    draw = ImageDraw.Draw(text_layer)

    # Calculate text size using textbbox
    bbox = draw.textbbox((0, 0), watermark_text, font=font)
    width = bbox[2] - bbox[0]
    height = bbox[3] - bbox[1]


    # Center the text
    x = (image.size[0] - width) / 2
    y = (image.size[1] - height) / 2

    #diagnoal line
    spacing = 100  # distance between lines
    for i in range(-image.size[1], image.size[0], spacing):
        draw.line([(i, 0), (i + image.size[1], image.size[1])], fill=(255, 255, 255, 128), width=2)

    # Draw watermark text
    draw.text((x, y), watermark_text, font=font, fill=(255, 255, 255, 128))

    # Combine image and watermark
    watermarked = Image.alpha_composite(image, text_layer)

    # Save as JPEG
    watermarked.convert("RGB").save("./watermark.jpg")


# Example usage
addWatermark("image.jpg")
