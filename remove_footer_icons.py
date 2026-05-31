import glob
import os

snippet = """                    <div style="margin-top: 20px; display: flex; gap: 15px;">
                        <a href="#" style="color: white; font-size: 1.5rem;">&#9635;</a> <!-- FB placeholder -->
                        <a href="#" style="color: white; font-size: 1.5rem;">&#9635;</a> <!-- IG placeholder -->
                        <a href="#" style="color: white; font-size: 1.5rem;">&#9635;</a> <!-- YT placeholder -->
                    </div>"""

for filepath in glob.glob('*.html'):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    if snippet in content:
        content = content.replace(snippet, "")
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Updated {filepath}")
