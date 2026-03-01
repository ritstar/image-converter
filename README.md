# Universal Image Converter

A straightforward, modern, dark-themed desktop application to easily convert between different image formats, complete with HEIC support and image compression.

## Features

- **Wide Format Support:** Converts to PNG, JPG/JPEG, WEBP, BMP, TIFF, and ICO.
- **HEIC Support:** Flawlessly reads Apple's High-Efficiency Image Container (HEIC/HEIF) files using `pillow-heif`.
- **Image Compression:** Includes a slider to adjust export quality (level of compression) for applicable formats (JPEG, WEBP) to decrease file storage size.
- **Transparency Handling:** Automatically handles and replaces alpha channels with a white background for non-transparent target formats like JPEG or BMP.
- **Modern UI:** Built on Tkinter but tailored with a sleek dark-mode surface.

## Prerequisites

- Python 3.7+

## Installation

1. Clone inside your desired directory:
   ```bash
   git clone <your-repo-url>
   cd "Image converter"
   ```

2. Create a virtual environment (recommended):
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

You can use the provided bash script to run it easily on Unix-like systems:
```bash
./run_converter.sh
```

Or just directly via python:
```bash
python3 image_convertor.py
```

### Conversion Steps
1. **Select Image:** Click to browse and select your source image.
2. **Select Format:** Choose your desired output format from the dropdown menu.
3. **Set Quality (Compress):** Adjust the slider (1-100) if exporting to a supported compressed format like JPEG/WEBP. Higher means less compression, lower means a smaller file size but with quality loss. 
4. **Convert & Save:** Click the button to process and automatically save the file in the same directory as the original, appended with `_converted`.
