import urllib.request
import os

urls = [
    "https://burnoutfitnessstudio.com/wp-content/uploads/2026/05/images-5.jpeg",
    "https://burnoutfitnessstudio.com/wp-content/uploads/2026/05/1765605970439.jpeg",
    "https://burnoutfitnessstudio.com/wp-content/uploads/2026/05/ChatGPT-Image-May-25-2026-05_04_36-PM.png",
    "https://burnoutfitnessstudio.com/wp-content/uploads/2026/05/fahad2.jpg"
]

target_dir = "d:/My websites projects/Burnout gym ondipudur/assets"

for url in urls:
    filename = url.split("/")[-1]
    target_path = os.path.join(target_dir, filename)
    print(f"Downloading {filename}...")
    try:
        urllib.request.urlretrieve(url, target_path)
        print("Success.")
    except Exception as e:
        print(f"Failed: {e}")
