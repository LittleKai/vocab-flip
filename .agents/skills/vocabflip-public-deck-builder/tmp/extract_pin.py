import urllib.request
import re

url = 'https://www.pinterest.com/pin/cute-tumblr-wallpaper-with-chinese-writing--85005511709772710/'
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'})
try:
    html = urllib.request.urlopen(req).read().decode('utf-8')
    links = re.findall(r'https://i\.pinimg\.com/originals/[^\s"\'<>]+', html)
    if links:
        print(links[0])
    else:
        links = re.findall(r'https://i\.pinimg\.com/[0-9x]+/[^\s"\'<>]+', html)
        if links:
            print(links[0])
        else:
            print("Not found")
except Exception as e:
    print(f"Error: {e}")
