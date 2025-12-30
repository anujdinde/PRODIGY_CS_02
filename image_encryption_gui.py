import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image

def encrypt_decrypt_image(mode):
    try:
        key = int(key_entry.get())
        if key < 0 or key > 255:
            raise ValueError

        input_path = file_path.get()
        if not input_path:
            messagebox.showerror("Error", "Please select an image file")
            return

        img = Image.open(input_path)
        img = img.convert("RGB")
        pixels = img.load()

        width, height = img.size

        for x in range(width):
            for y in range(height):
                r, g, b = pixels[x, y]
                pixels[x, y] = (r ^ key, g ^ key, b ^ key)

        save_path = filedialog.asksaveasfilename(
            defaultextension=".png",
            filetypes=[("PNG Files", "*.png"), ("JPG Files", "*.jpg")]
        )

        if save_path:
            img.save(save_path)
            messagebox.showinfo("Success", f"Image {mode}ed successfully!")

    except ValueError:
        messagebox.showerror("Error", "Key must be an integer between 0 and 255")

def browse_file():
    path = filedialog.askopenfilename(
        filetypes=[("Image Files", "*.png *.jpg *.jpeg")]
    )
    file_path.set(path)


root = tk.Tk()
root.title("Image Encryption & Decryption Tool")
root.geometry("400x300")
root.resizable(False, False)

file_path = tk.StringVar()

tk.Label(root, text="Image Encryption Tool", font=("Arial", 16, "bold")).pack(pady=10)

tk.Button(root, text="Browse Image", command=browse_file).pack(pady=5)

tk.Entry(root, textvariable=file_path, width=45).pack(pady=5)

tk.Label(root, text="Enter Secret Key (0-255):").pack(pady=5)
key_entry = tk.Entry(root)
key_entry.pack(pady=5)

tk.Button(root, text="Encrypt Image", bg="black", fg="black",
          command=lambda: encrypt_decrypt_image("Encrypt")).pack(pady=10)

tk.Button(root, text="Decrypt Image", bg="blue", fg="black",
          command=lambda: encrypt_decrypt_image("Decrypt")).pack(pady=5)

root.mainloop()
