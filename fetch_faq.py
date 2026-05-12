import urllib.request
from html.parser import HTMLParser

class MyParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.text = []
        self.record = False
        
    def handle_data(self, data):
        data = data.strip()
        if data:
            self.text.append(data)

req = urllib.request.Request('https://jobland.ai/en', headers={'User-Agent': 'Mozilla/5.0'})
try:
    html = urllib.request.urlopen(req).read().decode('utf-8')
    p = MyParser()
    p.feed(html)
    for i, t in enumerate(p.text):
        if 'Frequently Asked Questions' in t:
            for j in range(i, min(i+40, len(p.text))):
                print(p.text[j])
            break
except Exception as e:
    print(e)
