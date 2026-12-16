from PIL import Image
import os

SOURCE = "image_files"
OUTPUT = "processed_images"

os.makedirs(OUTPUT, exist_ok=True)

def process_images():

    for filename in os.listdir(SOURCE):

        path = os.path.join(SOURCE, filename)

        try:
            with Image.open(path) as img:

                original_size = img.size

                img.thumbnail((800, 800))

                new_name = os.path.splitext(filename)[0]
                output_path = os.path.join(
                    OUTPUT, new_name + ".jpg"
                )

                if img.mode != "RGB":
                    img = img.convert("RGB")

                img.save(output_path, quality=75)

                print("Processed:", filename)
                print("Original:", original_size)
                print("New size:", img.size)

        except Exception as error:
            print("Skipped:", filename, error)

    print("\nImage processing completed!")


process_images()