import os

def load_images_from_folder(folder_path):
    """
    Load all image file paths from a given folder.
    """
    supported_ext = ('.jpg', '.jpeg', '.png')
    image_files = [
        os.path.join(folder_path, f)
        for f in os.listdir(folder_path)
        if f.lower().endswith(supported_ext)
    ]

    if not image_files:
        print("⚠️ No image files found in the folder.")
    else:
        print(f"📂 Loaded {len(image_files)} image(s) from {folder_path}")

    return image_files
