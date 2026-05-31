import glob, re
for filepath in glob.glob('*.html'):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    if '&#9635;' in content:
        content = re.sub(r'<div style="margin-top: 20px; display: flex; gap: 15px;">\s*<a href="#" style="color: white; font-size: 1.5rem;">&#9635;</a>.*?</div>', '', content, flags=re.DOTALL)
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f'Cleaned {filepath}')
