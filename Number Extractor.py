from PIL import Image
import pytesseract as pyt
import os
import csv

# Path to your image folder
# Ensure you have a folder named 'images' in the same directory, or update this path
folder_path = os.path.join(os.getcwd(), "images")

# Output CSV file
output_file = "extracted_numbers.csv"

# Open CSV file for writing
with open(output_file, mode="w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["Extracted Numbers"])  # Header row

    # Loop through all files in the folder
    for filename in os.listdir(folder_path):
        if filename.lower().endswith((".jpg", ".png", ".jpeg")):
            img_path = os.path.join(folder_path, filename)

            # Open image
            img = Image.open(img_path)

            # Extract text
            text = pyt.image_to_string(img)

            # Split each line and write to CSV
            for line in text.splitlines():
                line = line.strip()
                if line:  # skip empty lines
                    writer.writerow([line])

print(f"✅ Extraction completed {output_file}")
