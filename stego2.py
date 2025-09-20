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

# === GUI ===
root = tk.Tk()
root.title("===[Ghost Layers Steganography]=== coded by: sacred G")
root.configure(bg="black")

# Fonts & colors
FONT = ("Courier New", 11, "bold")
FG = "#00FF00"
BG = "black"
BTN_STYLE = {"bg": BG, "fg": FG, "activebackground": FG, "activeforeground": BG, "font": FONT, "relief": "ridge", "bd": 2}

def styled_label(text, row, col):
    lbl = tk.Label(root, text=text, bg=BG, fg=FG, font=FONT)
    lbl.grid(row=row, column=col, sticky="e", padx=5, pady=5)
    return lbl

def styled_entry(row, col):
    entry = tk.Entry(root, width=50, bg=BG, fg=FG, insertbackground=FG, font=FONT, highlightbackground=FG, highlightcolor=FG)
    entry.grid(row=row, column=col, padx=5, pady=5)
    return entry

def styled_button(text, cmd, row, col, colspan=1):
    btn = tk.Button(root, text=text, command=cmd, **BTN_STYLE)
    btn.grid(row=row, column=col, columnspan=colspan, pady=10, padx=5)
    return btn

# Cover image row
styled_label("Cover Image:", 0, 0)
cover_entry = styled_entry(0, 1)
styled_button("Browse", lambda: browse_file(cover_entry), 0, 2)

# File to hide row
styled_label("File to Hide:", 1, 0)
hide_entry = styled_entry(1, 1)
styled_button("Browse", lambda: browse_file(hide_entry), 1, 2)

# Hide button
styled_button("Hide File", hide_file, 2, 1)

# Stego image row
styled_label("Stego Image:", 3, 0)
stego_entry = styled_entry(3, 1)
styled_button("Browse", lambda: browse_file(stego_entry), 3, 2)

# Extract button
styled_button("Extract File", extract_file, 4, 1)

root.mainloop()