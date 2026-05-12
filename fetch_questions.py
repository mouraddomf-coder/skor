import urllib.request
import json
from html.parser import HTMLParser

class MyParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.text = []
        
    def handle_data(self, data):
        data = data.strip()
        if data:
            self.text.append(data)

def fetch_page(url):
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    try:
        html = urllib.request.urlopen(req).read().decode('utf-8')
        p = MyParser()
        p.feed(html)
        return p.text
    except Exception as e:
        return str(e)

print(fetch_page('https://jobland.ai/tailor/application-boost'))
