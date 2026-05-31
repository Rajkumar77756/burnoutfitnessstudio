import re

filepath = r'C:\Users\Bright_PC\.gemini\antigravity\brain\9f51f59c-082e-409c-93f5-86bb2363dcc8\.system_generated\steps\545\content.md'
try:
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    links = set(re.findall(r'https://(?:www\.)?(?:facebook|instagram|youtube)\.com/[^\s\]\)\"]*', content))
    print("SOCIAL LINKS FOUND:")
    for link in links:
        print(link)
except Exception as e:
    print(f"Error: {e}")
