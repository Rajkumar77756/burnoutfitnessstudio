import urllib.request
from bs4 import BeautifulSoup
import re

url = "https://burnoutfitnessstudio.com/franchise/"
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
try:
    html = urllib.request.urlopen(req).read()
    soup = BeautifulSoup(html, 'html.parser')
    
    # Let's find images near these texts
    keywords = ["Operations Support", "HR Support", "Admin Support", "Financial Support"]
    for keyword in keywords:
        elem = soup.find(string=re.compile(keyword))
        if elem:
            parent = elem.find_parent('div', class_=re.compile('.*'))
            # search up to find the widget container
            widget = elem.find_parent(class_=re.compile('elementor-widget'))
            if widget:
                imgs = widget.find_all('img')
                for img in imgs:
                    print(f"Found for {keyword}: {img.get('src')}")
            else:
                print(f"No widget found for {keyword}")
        else:
            print(f"Not found: {keyword}")
            
except Exception as e:
    print(f"Error: {e}")
