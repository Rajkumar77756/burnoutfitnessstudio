from PIL import Image
import os

images = [
    r"d:\My websites projects\Burnout gym ondipudur\assets\silver-small-683x1024.png",
    r"d:\My websites projects\Burnout gym ondipudur\assets\gold-small.png",
    r"d:\My websites projects\Burnout gym ondipudur\assets\diamond-.png"
]

for img_path in images:
    try:
        if os.path.exists(img_path):
            img = Image.open(img_path).convert("RGBA")
            bg = Image.new("RGBA", img.size, (255, 255, 255, 0))
            diff = Image.composite(img, bg, img)
            bbox = img.getbbox()
            
            if bbox:
                print(f"Cropping {os.path.basename(img_path)} from {img.size} to {bbox}")
                cropped_img = img.crop(bbox)
                cropped_img.save(img_path)
            else:
                print(f"No bounding box found for {os.path.basename(img_path)}")
        else:
            print(f"Not found: {img_path}")
    except Exception as e:
        print(f"Error processing {img_path}: {e}")
