import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image
import cv2
import os

class ImageConverter:
    def __init__(self, root):
        self.root = root
        self.root.title("Image Converter")
        self.file_paths = []

        # Upload Button
        self.upload_btn = tk.Button(root, text="Upload Image(s)", command=self.upload_images)
        self.upload_btn.pack(pady=10)

        # Format Dropdown
        self.format_var = tk.StringVar(root)
        self.format_var.set(".jpg")  # default
        formats = [".jpg", ".png", ".bmp", ".gif"]
        self.format_menu = tk.OptionMenu(root, self.format_var, *formats)
        self.format_menu.pack(pady=5)

        # Resize Options
        tk.Label(root, text="Resize (optional)").pack()
        self.width_entry = tk.Entry(root)
        self.width_entry.insert(0, "Width")
        self.width_entry.pack()
        self.height_entry = tk.Entry(root)
        self.height_entry.insert(0, "Height")
        self.height_entry.pack()

        # Compression (only works for JPG)
        tk.Label(root, text="Compression (0-100)").pack()
        self.quality_entry = tk.Entry(root)
        self.quality_entry.insert(0, "80")
        self.quality_entry.pack()

        # Convert Button
        self.convert_btn = tk.Button(root, text="Convert", command=self.convert_images)
        self.convert_btn.pack(pady=10)

    def upload_images(self):
        self.file_paths = filedialog.askopenfilenames(filetypes=[("Image files", "*.png;*.jpg;*.jpeg;*.bmp;*.gif")])
        if self.file_paths:
            messagebox.showinfo("Success", f"{len(self.file_paths)} image(s) uploaded!")

    def convert_images(self):
        if not self.file_paths:
            messagebox.showwarning("Error", "No image uploaded!")
            return

        output_format = self.format_var.get()
        width = self.width_entry.get()
        height = self.height_entry.get()
        quality = self.quality_entry.get()

        # Output directory
        output_dir = filedialog.askdirectory(title="Select Output Directory")
        if not output_dir:
            return

        try:
            for img_path in self.file_paths:
                img = Image.open(img_path)

                # Resize if values are valid
                if width.isdigit() and height.isdigit():
                    img = img.resize((int(width), int(height)))

                base_name = os.path.basename(img_path)
                new_name = os.path.splitext(base_name)[0] + output_format
                output_path = os.path.join(output_dir, new_name)

                # Save with compression if JPG
                if output_format.lower() == ".jpg":
                    img = img.convert("RGB")  # Ensure no alpha channel
                    img.save(output_path, quality=int(quality))
                else:
                    img.save(output_path)

            messagebox.showinfo("Done", "All images converted successfully!")
        except Exception as e:
            messagebox.showerror("Error", f"Something went wrong:\n{e}")

# Main Application
if __name__ == "__main__":
    root = tk.Tk()
    app = ImageConverter(root)
    root.mainloop()
