import urllib.request
import re

url = "https://jobland.ai/en"
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
try:
    html = urllib.request.urlopen(req).read().decode('utf-8')
    js_files = set(re.findall(r'src="([^"]+\.js)"', html))
    print(f"Found {len(js_files)} JS files")
    
    for js in js_files:
        js_url = js if js.startswith('http') else 'https://jobland.ai' + (js if js.startswith('/') else '/' + js)
        try:
            js_content = urllib.request.urlopen(urllib.request.Request(js_url, headers={'User-Agent': 'Mozilla/5.0'})).read().decode('utf-8')
            questions = re.findall(r'"([^"]+\?)"', js_content)
            if questions:
                print(f"--- {js_url} ---")
                for q in set(questions):
                    if len(q) > 10 and not q.startswith('http') and not q.startswith('/'):
                        print(q)
        except:
            pass
except Exception as e:
    print("Error:", e)
