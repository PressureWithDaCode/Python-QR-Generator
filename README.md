# Python QR Code Generator

A standalone Python script that converts URLs or text into functional QR code images.

## Features

✅ **User-Friendly Input**: Prompts for URL/text, filename, and colors
✅ **Color Customization**: Choose colors for both QR code and background
✅ **Error Handling**: Validates input and prevents crashes from blank entries
✅ **PNG Output**: Generates high-quality PNG images

## Setup Instructions

### Step 1: Install Required Library
Open your terminal/command prompt and run:

```bash
pip install qrcode[pil]
```

This installs:
- **qrcode**: Library for generating QR codes
- **Pillow (PIL)**: Image processing library

### Step 2: Run the Script
Navigate to the project directory and run:

```bash
python qr_generator.py
```

## Usage

When you run the script, you'll be prompted to:

1. **Enter URL or text**: Type the content you want to encode (e.g., `https://google.com`)
2. **Enter filename**: Choose a name for your output file (e.g., `my_code`)
3. **Enter QR code color**: Pick a color for the QR code pattern
4. **Enter background color**: Pick a color for the background

### Supported Colors
- red, blue, green, black, white, yellow, purple, orange, pink, cyan

## Example Run

```
==================================================
Welcome to QR Code Generator!
==================================================
Enter URL or text to encode: https://google.com
Enter filename (without .png): my_code
Enter QR code color (red, blue, green, ...): blue
Enter background color (red, blue, green, ...): white

==================================================
✅ Success! my_code.png has been generated.
==================================================
```

## Project Structure

```
QR code/
├── qr_generator.py    # Main script
├── README.md           # This file
└── my_code.png        # Generated output (created after running)
```

## Error Handling

- **Blank Input**: If you leave any field blank, the script will ask you to try again
- **Invalid Colors**: If you enter an unsupported color, you'll be prompted to pick from the list
- **File Issues**: Any file-related errors are caught and displayed clearly

## Key Concepts Covered

- **Variables**: Storing user input and configuration
- **User Input**: Using `input()` to get data from users
- **Library Imports**: Using external libraries (qrcode, PIL)
- **Error Handling**: Try-except blocks and input validation
- **Functions**: Modular code with reusable functions

## Troubleshooting

**Error: "No module named 'qrcode'"**
→ Run: `pip install qrcode[pil]`

**Error: "No module named 'PIL'"**
→ Run: `pip install Pillow`

**Script won't generate file**
→ Make sure you have write permissions in the directory
