import tkinter as tk
from tkinter import filedialog, messagebox
import os

MARKER = b'STEGOFILESTART'

def browse_file(entry):
    filepath = filedialog.askopenfilename()
    if filepath:
        entry.delete(0, tk.END)
        entry.insert(0, filepath)

def hide_file():
    cover_image = cover_entry.get()
    file_to_hide = hide_entry.get()
    
    if not os.path.isfile(cover_image) or not os.path.isfile(file_to_hide):
        messagebox.showerror("Error", "Please select valid files.")
        return

    output_file = filedialog.asksaveasfilename(defaultextension=".png", filetypes=[("PNG files", "*.png"), ("All files", "*.*")])
    if not output_file:
        return
    
    try:
        with open(cover_image, "rb") as img, open(file_to_hide, "rb") as f:
            img_data = img.read()
            hidden_data = f.read()
        
        with open(output_file, "wb") as out:
            out.write(img_data)
            out.write(MARKER)
            out.write(hidden_data)
        
        messagebox.showinfo("Success", f"File hidden successfully in {output_file}")
    except Exception as e:
        messagebox.showerror("Error", str(e))

def extract_file():
    stego_file = stego_entry.get()
    
    if not os.path.isfile(stego_file):
        messagebox.showerror("Error", "Please select a valid file.")
        return

    output_file = filedialog.asksaveasfilename(filetypes=[("All files", "*.*")])
    if not output_file:
        return
    
    try:
        with open(stego_file, "rb") as f:
            data = f.read()
        
        index = data.find(MARKER)
        if index == -1:
            messagebox.showerror("Error", "No hidden file found.")
            return
        
        hidden_data = data[index + len(MARKER):]
        with open(output_file, "wb") as out:
            out.write(hidden_data)
        
        messagebox.showinfo("Success", f"Hidden file extracted to {output_file}")
    except Exception as e:
        messagebox.showerror("Error", str(e))

# GUI
root = tk.Tk()
root.title("File Steganography")

tk.Label(root, text="Cover Image:").grid(row=0, column=0, sticky="e")
cover_entry = tk.Entry(root, width=50)
cover_entry.grid(row=0, column=1)
tk.Button(root, text="Browse", command=lambda: browse_file(cover_entry)).grid(row=0, column=2)

tk.Label(root, text="File to Hide:").grid(row=1, column=0, sticky="e")
hide_entry = tk.Entry(root, width=50)
hide_entry.grid(row=1, column=1)
tk.Button(root, text="Browse", command=lambda: browse_file(hide_entry)).grid(row=1, column=2)

tk.Button(root, text="Hide File", command=hide_file).grid(row=2, column=1, pady=10)

tk.Label(root, text="Stego Image:").grid(row=3, column=0, sticky="e")
stego_entry = tk.Entry(root, width=50)
stego_entry.grid(row=3, column=1)
tk.Button(root, text="Browse", command=lambda: browse_file(stego_entry)).grid(row=3, column=2)

tk.Button(root, text="Extract File", command=extract_file).grid(row=4, column=1, pady=10)

root.mainloop()