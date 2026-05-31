import urllib.request
import re

urls = [
    "https://burnoutfitnessstudio.com/about-us/",
    "https://burnoutfitnessstudio.com/branches/",
    "https://burnoutfitnessstudio.com/franchise/"
]

def clean_html(raw_html):
    # remove script and style
    cleanr = re.compile('<script.*?</script>|<style.*?</style>', re.DOTALL)
    cleantext = re.sub(cleanr, '', raw_html)
    # remove other tags
    cleanr = re.compile('<.*?>')
    cleantext = re.sub(cleanr, '\n', cleantext)
    # remove empty lines
    lines = [line.strip() for line in cleantext.split('\n') if line.strip()]
    return '\n'.join(lines)

with open("scraped_content.txt", "w", encoding="utf-8") as f:
    for url in urls:
        f.write(f"\n\n{'='*20}\nURL: {url}\n{'='*20}\n")
        try:
            req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
            html = urllib.request.urlopen(req).read().decode('utf-8')
            text = clean_html(html)
            f.write(text)
        except Exception as e:
            f.write(f"Error: {e}")
