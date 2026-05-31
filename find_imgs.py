import urllib.request
import re

url = "https://burnoutfitnessstudio.com/franchise/"
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
try:
    html = urllib.request.urlopen(req).read().decode('utf-8')
    
    # Extract all image sources
    imgs = re.findall(r'<img[^>]+src="([^">]+)"', html)
    unique_imgs = set(imgs)
    
    for img in unique_imgs:
        if 'wp-content/uploads' in img:
            print(img)
            
except Exception as e:
    print(f"Error: {e}")
