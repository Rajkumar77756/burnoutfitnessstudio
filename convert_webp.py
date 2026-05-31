import os
import glob
import re
import subprocess
import sys

def install_pillow():
    try:
        import PIL
    except ImportError:
        print("Installing Pillow...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "Pillow"])

install_pillow()
from PIL import Image

def convert_and_update(directory):
    # Get all HTML and CSS files
    files_to_update = glob.glob(os.path.join(directory, '*.html')) + glob.glob(os.path.join(directory, '*.css'))
    
    # Get all images in assets directory
    assets_dir = os.path.join(directory, 'assets')
    if not os.path.exists(assets_dir):
        print("Assets directory not found.")
        return

    images = glob.glob(os.path.join(assets_dir, '*.png')) + \
             glob.glob(os.path.join(assets_dir, '*.jpg')) + \
             glob.glob(os.path.join(assets_dir, '*.jpeg'))

    # Keep track of replacements
    replacements = {}

    print(f"Found {len(images)} images to convert.")
    
    for img_path in images:
        try:
            filename = os.path.basename(img_path)
            name, ext = os.path.splitext(filename)
            
            # Skip if it's already webp (glob shouldn't catch it but just in case)
            if ext.lower() == '.webp':
                continue
                
            new_filename = name + '.webp'
            new_img_path = os.path.join(assets_dir, new_filename)
            
            # Convert image
            with Image.open(img_path) as img:
                img.save(new_img_path, 'webp')
                
            print(f"Converted {filename} -> {new_filename}")
            
            # Add to replacement dictionary (escape for regex later if needed, but direct string replace is safer for URLs)
            # URL encoded spaces might be in HTML (e.g. mobile%20home.jpg)
            import urllib.parse
            encoded_old = urllib.parse.quote(filename)
            encoded_new = urllib.parse.quote(new_filename)
            
            replacements[filename] = new_filename
            if filename != encoded_old:
                replacements[encoded_old] = encoded_new
                
        except Exception as e:
            print(f"Failed to convert {img_path}: {e}")

    print(f"Updating {len(files_to_update)} HTML/CSS files...")
    
    for file_path in files_to_update:
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
                
            original_content = content
            
            # Apply all replacements
            for old_str, new_str in replacements.items():
                content = content.replace(old_str, new_str)
                
            if content != original_content:
                with open(file_path, 'w', encoding='utf-8') as f:
                    f.write(content)
                print(f"Updated references in {os.path.basename(file_path)}")
                
        except Exception as e:
            print(f"Failed to update {file_path}: {e}")
            
    print("All done!")

if __name__ == '__main__':
    project_dir = r"d:\My websites projects\Burnout gym ondipudur\Burnout gym ondipudur"
    convert_and_update(project_dir)
