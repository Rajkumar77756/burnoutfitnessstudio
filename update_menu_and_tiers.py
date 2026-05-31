import glob
import os

html_files = glob.glob('*.html')

for filepath in html_files:
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # 1. Update Menu
    # Find the franchise.html link and insert pricing right after it
    if '<li><a href="franchise.html">Franchise</a></li>' in content and '<li><a href="index.html#pricing">Pricing</a></li>' not in content:
        content = content.replace(
            '<li><a href="franchise.html">Franchise</a></li>',
            '<li><a href="franchise.html">Franchise</a></li>\n                <li><a href="index.html#pricing">Pricing</a></li>'
        )
    
    # 2. Update Tier Images in franchise.html
    if filepath == 'franchise.html':
        content = content.replace('src="assets/silver-small-683x1024.png"', 'src="assets/silver-icon.png"')
        content = content.replace('src="assets/gold-small.png"', 'src="assets/gold-icon.png"')
        content = content.replace('src="assets/diamond-.png"', 'src="assets/diamond-icon-.png"')
        
        # Ensure gap is 10px
        if 'style="gap: 10px;"' not in content:
            content = content.replace('<div class="tier-grid" data-aos="fade-up">', '<div class="tier-grid" data-aos="fade-up" style="gap: 10px;">')

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)
        
print("Updated all HTML files!")
