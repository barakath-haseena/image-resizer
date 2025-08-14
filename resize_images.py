import os
from PIL import Image

input_folder = "images"
output_folder = "resized_images"

if not os.path.exists(output_folder):
	os.makedirs(output_folder)

for filename in os.listdir(input_folder):
	file_path = os.path.join(input_folder, filename)

	try:
		with Image.open(file_path) as img:
			resized_img = img.resize((500, 500))

			name_without_ext = os.path.splitext(filename)[0]

			output_path = os.path.join(output_folder, f"{name_without_ext}.png")
			resized_img.save(output_path, "PNG")

			print(f"Saved {output_path}")

	except Exception as e:
		print(f"Could not process {filename}: {e}")