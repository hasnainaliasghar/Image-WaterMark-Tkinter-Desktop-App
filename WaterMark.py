from tkinter import Tk,filedialog,Label,Button,messagebox,Entry
from tkinterdnd2 import DND_FILES, TkinterDnD
from PIL import Image, ImageDraw, ImageFont, ImageTk

def on_entry_click(event):
    if entry.get() == 'Enter Watermark':
        entry.delete(0, "end")  # Remove placeholder
        entry.config(fg='black')  # Change text color

def on_focusout(event):
    if entry.get() == '':
        entry.insert(0, 'Enter Watermark')  # Restore placeholder
        entry.config(fg='grey')  # Change color back to grey



def load_image(path):
    global img_path
    img_path = path
    if img_path:
        uploadimage()

#drag and drop file
def drop_file(event):
    path = event.data.strip("{}")
    load_image(path)

#opens Dialogue Box To upload image Manually
def open_file_dialogue():
    path = filedialog.askopenfilename(filetypes=[('Image Files', '*.png;*.jpg;*.jpeg')])
    if path:
        load_image(path)

def uploadimage():
    global img_tk

    if img_path:
        # Open the image with PIL
        img_pil = Image.open(img_path)

        # Optional: resize image to fit label (max 300x300)
        max_width, max_height = 500, 300
        img_width, img_height = img_pil.size
        ratio = min(max_width / img_width, max_height / img_height)
        new_size = (int(img_width * ratio), int(img_height * ratio))
        img_pil = img_pil.resize(new_size, Image.Resampling.LANCZOS)

        root.geometry("400x700")

        # Convert to ImageTk for Tkinter
        img_tk = ImageTk.PhotoImage(img_pil)

        # Update the label with the image
        img.config(image=img_tk, text="")  # Remove text

        img.image = img_tk


def addWatermark():
    watermark_text = entry.get()

    # Open image
    image = Image.open(img_path).convert('RGBA')

    # Create text layer
    text_layer = Image.new("RGBA", image.size, (255, 255, 255, 0))

    # Set font size relative to image width
    font_size = int(min(image.size)/10) # 5% of image width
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
        label.config(text=f"Saved Successfully!")


#GUI
root = TkinterDnD.Tk()
root.title("Watermark App")
root.geometry("450x450")
root.configure(bg="#f0f0f5")  # soft background color

# Custom fonts
title_font = ("Helvetica", 16, "bold")
label_font = ("Helvetica", 12)
button_font = ("Helvetica", 11, "bold")
entry_font = ("Helvetica", 11)

# Title label
label = Label(root, text="Add Watermark to Image File", font=title_font, bg="#f0f0f5", fg="#333333")
label.grid(row=0, column=0, pady=(20, 10), padx=10)

# Image placeholder + drag & drop label (combined)
img = Label(root, text="Drag & Drop Image Here\nor Click Upload",
            font=label_font, bg="#ffffff", fg="#666666",
            relief="ridge", bd=2)
img.grid(row=1, column=0, pady=10, padx=10)

# Enable drag & drop on this single label
img.drop_target_register(DND_FILES)
img.dnd_bind("<<Drop>>", drop_file)



# Upload Button
uploadbutton = Button(root, text="Upload Image", command=open_file_dialogue, font=button_font, bg="#4CAF50", fg="white", width=20)
uploadbutton.grid(row=2, column=0, pady=10)

# Entry for watermark text
entry = Entry(root, width=30, font=entry_font, bd=2, relief="groove")
entry.grid(row=3, column=0, pady=10)
entry.insert(0, "Enter Watermark")
# Bind focus in/out events
entry.bind('<FocusIn>', on_entry_click)
entry.bind('<FocusOut>', on_focusout)

# Add Watermark Button
watermark_btn = Button(root, text="Add Watermark", command=addWatermark, font=button_font, bg="#2196F3", fg="white", width=20)
watermark_btn.grid(row=4, column=0, pady=15)

# Optional: make widgets expand nicely
for i in range(5):
    root.grid_rowconfigure(i, weight=1)
root.grid_columnconfigure(0, weight=1)

root.mainloop()

