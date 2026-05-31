import glob
import os

html_files = glob.glob('*.html')
target = '<a href="index.html" class="navbar-brand">BURN<span style="color: var(--color-text);">OUT</span></a>'
replacement = '<a href="index.html" class="navbar-brand"><img src="assets/Logo.png" alt="Burnout Gym"></a>'

for file in html_files:
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    if target in content:
        new_content = content.replace(target, replacement)
        with open(file, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f"Updated {file}")
    else:
        print(f"Target not found in {file}")
