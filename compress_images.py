import os
from PIL import Image

assets_dir = r"d:\My websites projects\Burnout gym ondipudur\assets"

for filename in os.listdir(assets_dir):
    if filename.lower().endswith(('.png', '.jpg', '.jpeg', '.webp')):
        filepath = os.path.join(assets_dir, filename)
        size_mb = os.path.getsize(filepath) / (1024 * 1024)
        
        # Compress images larger than 0.5 MB
        if size_mb > 0.5:
            try:
                print(f"Compressing {filename} ({size_mb:.2f} MB)...")
                img = Image.open(filepath)
                # Ensure RGBA for pngs to keep transparency
                if img.mode != 'RGBA' and img.mode != 'RGB':
                    img = img.convert('RGBA')
                
                # We'll save it as the same format but optimized
                if filename.lower().endswith('.png'):
                    img.save(filepath, format="PNG", optimize=True)
                else:
                    img = img.convert('RGB')
                    img.save(filepath, quality=85, optimize=True)
                
                new_size_mb = os.path.getsize(filepath) / (1024 * 1024)
                print(f"  -> Reduced to {new_size_mb:.2f} MB")
            except Exception as e:
                print(f"Error compressing {filename}: {e}")
