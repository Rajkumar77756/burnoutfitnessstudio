import urllib.request
import re
import json

urls = {
    "about": "https://burnoutfitnessstudio.com/about-us/",
    "branches": "https://burnoutfitnessstudio.com/branches/",
    "franchise": "https://burnoutfitnessstudio.com/franchise/"
}

all_images = {}

for name, url in urls.items():
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        html = urllib.request.urlopen(req).read().decode('utf-8')
        
        # Find all src in img tags or background-images
        imgs = re.findall(r'<img[^>]+src="([^">]+)"', html)
        bg_imgs = re.findall(r'background-image:\s*url\(([^)]+)\)', html)
        
        all_images[name] = list(set(imgs + [bg.strip('\'"') for bg in bg_imgs]))
    except Exception as e:
        all_images[name] = [f"Error: {e}"]

with open("found_images.json", "w") as f:
    json.dump(all_images, f, indent=4)
    
print("Images found and saved to found_images.json")
