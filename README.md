# Screenshot Phone Number Extractor

This is a simple Python tool that extracts text (specifically designed for phone numbers or similar data) from images using Optical Character Recognition (OCR). It processes all images in a specified folder and saves the extracted text into a CSV file.

## Features
- Supports `.jpg`, `.jpeg`, and `.png` image formats.
- Uses **Tesseract OCR** for accurate text extraction.
- Automatically saves results to `extracted_numbers.csv`.
- Easy to use: just drop your images in a folder and run the script.

## Prerequisites
Before running the tool, ensure you have the following installed:

1. **Python 3.x**
2. **Tesseract OCR Engine**:
   - **Windows**: [Download Tesseract Installer](https://github.com/UB-Mannheim/tesseract/wiki) and install it. Add the installation path (e.g., `C:\Program Files\Tesseract-OCR`) to your system's PATH environment variable.
   - **Linux**: `sudo apt install tesseract-ocr`
   - **macOS**: `brew install tesseract`

## Installation

1. Clone this repository:
   ```bash
   git clone https://github.com/AlenSarangSatheesh/Screenshot_Phone-Number_Extractor.git
   cd Screenshot_Phone-Number_Extractor
   ```

2. Install the required Python libraries:
   ```bash
   pip install -r requirements.txt
   ```

## How to Use

1. Create a folder named `images` in the project directory (if it doesn't already exist).
2. Place your screenshot images (files with `.jpg`, `.png`, or `.jpeg` extensions) into the `images` folder.
3. Run the script:
   ```bash
   python "Number Extractor.py"
   ```
4. Once completed, you will find a new file named `extracted_numbers.csv` in the directory containing all the extracted text.

## Configuration
The script looks for images in a folder relative to where the script is run. You can modify the `Number Extractor.py` file if you wish to change the input folder name or output CSV filename.

## License
This project is open-source and available for use.
