import os
from PIL import Image

# --- Configuration ---
input_folder = r"C:\Users\Hp\Desktop\input_images"  # Your image folder
output_folder = r"C:\Users\Hp\Desktop\output_images"  # Folder to save resized images
new_size = (300, 300)  # Desired size (width, height)
output_format = "JPEG"  # Format to save images ('JPEG', 'PNG', etc.)

# Create output folder if it doesn't exist
os.makedirs(output_folder, exist_ok=True)

# Loop through all files in the input folder
for filename in os.listdir(input_folder):
    file_path = os.path.join(input_folder, filename)

    # Only process image files
    if filename.lower().endswith((".png", ".jpg", ".jpeg", ".bmp", ".gif", ".tiff")):
        try:
            # Open and resize image
            img = Image.open(file_path)
            img_resized = img.resize(new_size, Image.LANCZOS)

            # Create output file path (change extension based on format)
            output_filename = os.path.splitext(filename)[0] + "." + output_format.lower()
            output_path = os.path.join(output_folder, output_filename)

            # Save resized image
            img_resized.save(output_path, output_format)
            print(f"Resized and saved: {output_filename}")

        except Exception as e:
            print(f"Error processing {filename}: {e}")

print("✅ All images resized successfully!")
