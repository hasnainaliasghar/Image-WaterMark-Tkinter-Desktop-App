from tkinter import Tk,filedialog,Label,Button,messagebox,Entry
from PIL import Image, ImageDraw, ImageFont

def uploadimage():
    global img_path
    img_path = filedialog.askopenfilename(filetypes=[('Image Files', '*.png;''*.jpg;''*.jpeg')])
    if img_path:
        label.config(text=f"Selected : {img_path}")

def addWatermark():
    watermark_text = entry.get()

    # Open image
    image = Image.open(img_path).convert('RGBA')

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

    # Save Image
    save_path = filedialog.asksaveasfilename(defaultextension=".png", filetypes=[('PNG files', '*.png'), ('JPEG files', '*.jpg;*.jpeg')])
    if save_path:
        watermarked.convert("RGB").save(save_path)
        label.config(text=f"Saved : {save_path}")


#GUI
root = Tk()
root.title("Watermark Add")
root.geometry("400x400")

label = Label(root, text="Watermark Add")
label.pack(pady=10)

uploadbutton = Button(root, text="Upload Image", command=uploadimage)
uploadbutton.pack(pady=5)

entry = Entry(root,width=30)
entry.pack(pady=5)
entry.insert(0, "Enter Watermark")

watermark_btn = Button(root, text="Add Watermark", command=addWatermark)
watermark_btn.pack(pady=10)

root.mainloop()

