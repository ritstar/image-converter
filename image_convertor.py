import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from PIL import Image
import os
import pillow_heif

# Register HEIF opener for HEIC support
pillow_heif.register_heif_opener()

class ImageConverterApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Universal Image Converter")
        self.root.geometry("480x420")
        self.root.resizable(False, False)
        
        # Color Scheme - Modern Dark Theme
        self.bg_color = "#1e1e2e"
        self.surface_color = "#313244"
        self.fg_color = "#cdd6f4"
        self.accent_color = "#89b4fa"
        self.btn_color = "#a6e3a1"
        self.btn_fg = "#11111b"
        self.btn_hover = "#94e2d5"
        
        self.root.configure(bg=self.bg_color)

        # Variables
        self.selected_file_path = ""
        self.quality_var = tk.IntVar(value=80)
        
        # --- UI Layout ---

        # Title Label
        title_label = tk.Label(root, text="Image Format Converter", font=("Helvetica", 20, "bold"), bg=self.bg_color, fg=self.accent_color)
        title_label.pack(pady=(25, 15))

        # Main Content Frame
        content_frame = tk.Frame(root, bg=self.surface_color, padx=20, pady=20, highlightbackground="#45475a", highlightthickness=1)
        content_frame.pack(fill=tk.BOTH, expand=False, padx=30, pady=10)

        # Step 1: File Selection
        self.select_btn = tk.Button(content_frame, text="1. Select Image", command=self.select_file, bg=self.accent_color, fg=self.btn_fg, font=("Helvetica", 12, "bold"), relief="flat", width=25, cursor="hand2")
        self.select_btn.pack(pady=5)

        self.file_label = tk.Label(content_frame, text="No file selected", bg=self.surface_color, fg="#bac2de", wraplength=380, font=("Helvetica", 10, "italic"))
        self.file_label.pack(pady=(0, 15))

        # Step 2: Format Selection
        format_frame = tk.Frame(content_frame, bg=self.surface_color)
        format_frame.pack(pady=5, fill=tk.X)
        
        tk.Label(format_frame, text="2. Convert to format: ", bg=self.surface_color, fg=self.fg_color, font=("Helvetica", 11)).pack(side=tk.LEFT, padx=5)
        
        # Broadly usable formats
        self.formats = ["PNG", "JPG", "JPEG", "WEBP", "BMP", "TIFF", "ICO"]
        self.format_var = tk.StringVar()
        
        style = ttk.Style()
        style.theme_use('clam')
        style.configure('TCombobox', fieldbackground=self.bg_color, background=self.surface_color, foreground="white")
        
        self.format_combobox = ttk.Combobox(format_frame, textvariable=self.format_var, values=self.formats, state="readonly", width=10, font=("Helvetica", 11))
        self.format_combobox.current(0) # Default to PNG
        self.format_combobox.pack(side=tk.RIGHT, padx=5)
        
        # Step 3: Compression Slider
        compression_frame = tk.Frame(content_frame, bg=self.surface_color)
        compression_frame.pack(pady=(15, 10), fill=tk.X)
        
        tk.Label(compression_frame, text="3. Quality (Compress): ", bg=self.surface_color, fg=self.fg_color, font=("Helvetica", 11)).pack(side=tk.LEFT, padx=5)
        
        self.quality_slider = tk.Scale(compression_frame, from_=1, to=100, orient=tk.HORIZONTAL, variable=self.quality_var, bg=self.surface_color, fg=self.accent_color, highlightthickness=0, length=180, troughcolor=self.bg_color, relief="flat", sliderrelief="flat")
        self.quality_slider.pack(side=tk.RIGHT, padx=5)

        # Step 4: Convert Button
        self.convert_btn = tk.Button(root, text="Convert & Save Image", command=self.convert_image, bg=self.btn_color, fg=self.btn_fg, font=("Helvetica", 14, "bold"), relief="flat", width=25, pady=8, cursor="hand2")
        self.convert_btn.pack(pady=15)

    def select_file(self):
        # Open file dialog allowing common image types
        filetypes = (
            ("Images", "*.png;*.jpg;*.jpeg;*.webp;*.bmp;*.tiff;*.gif;*.ico;*.heic;*.heif"),
            ("All files", "*.*")
        )
        filename = filedialog.askopenfilename(title="Select an Image", filetypes=filetypes)
        
        if filename:
            self.selected_file_path = filename
            display_name = os.path.basename(filename)
            self.file_label.config(text=f"Selected: {display_name}", fg=self.accent_color, font=("Helvetica", 10, "bold"))

    def convert_image(self):
        if not self.selected_file_path:
            messagebox.showwarning("Warning", "Please select an image first.")
            return

        target_format = self.format_var.get().lower()
        quality_val = self.quality_var.get()
        
        # Handle 'jpg' vs 'jpeg' naming convention
        if target_format == 'jpg':
            target_format = 'jpeg'

        try:
            # Open the image using Pillow
            img = Image.open(self.selected_file_path)
            
            # Prepare output filename
            directory = os.path.dirname(self.selected_file_path)
            original_name = os.path.splitext(os.path.basename(self.selected_file_path))[0]
            output_path = os.path.join(directory, f"{original_name}_converted.{target_format}")

            # IMPORTANT: Handle Transparency (Alpha Channel)
            if target_format in ['jpeg', 'bmp', 'ico'] and img.mode in ('RGBA', 'LA'):
                background = Image.new("RGB", img.size, (255, 255, 255))
                background.paste(img, mask=img.split()[3]) # 3 is the alpha channel
                img = background
            elif target_format in ['jpeg', 'bmp'] and img.mode == 'P':
                img = img.convert("RGB")

            # Save the new image with compression/quality settings
            # Quality is supported by JPEG and WEBP
            if target_format in ['jpeg', 'webp']:
                img.save(output_path, format=target_format.upper(), quality=quality_val, optimize=True)
            elif target_format == 'png':
                # PNG uses 'optimize' but quality is not standard (it uses compress_level 0-9 usually)
                img.save(output_path, format=target_format.upper(), optimize=True)
            else:
                img.save(output_path, format=target_format.upper())
            
            messagebox.showinfo("Success", f"Image saved successfully!\nSaved at: {output_path}")

        except Exception as e:
            messagebox.showerror("Error", f"Failed to convert image.\nError: {str(e)}")

# --- Main Execution ---
if __name__ == "__main__":
    root = tk.Tk()
    app = ImageConverterApp(root)
    root.mainloop()