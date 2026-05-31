import glob

old_yt = 'https://www.youtube.com/@burnoutfitnessstudio'
new_yt = 'https://youtube.com/@burnoutunisexfitnessstudio?si=ApV-qEJENNcSGJVc'

old_ig = 'https://www.instagram.com/burnoutfitnessstudio'
new_ig = 'https://www.instagram.com/burnoutondipudur/'

old_fb = 'https://www.facebook.com/burnoutfitnessstudio'
new_fb = 'https://www.facebook.com/burnoutunisexfitnessstudio'

for file in glob.glob('*.html'):
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    updated_content = content.replace(old_yt, new_yt).replace(old_ig, new_ig).replace(old_fb, new_fb)
    
    if updated_content != content:
        with open(file, 'w', encoding='utf-8') as f:
            f.write(updated_content)
        print(f"Updated {file}")
