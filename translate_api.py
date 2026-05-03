import json
import urllib.request
import urllib.parse
import re
import time

def translate_text(text):
    if not text.strip():
        return text
    
    url = "https://translate.googleapis.com/translate_a/single?client=gtx&sl=ar&tl=en&dt=t&q=" + urllib.parse.quote(text)
    
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    try:
        response = urllib.request.urlopen(req)
        data = json.loads(response.read().decode('utf-8'))
        translation = "".join([sentence[0] for sentence in data[0]])
        return translation
    except Exception as e:
        print(f"Error translating: {e}")
        return text

def update_translations():
    with open('arabic_strings.json', 'r', encoding='utf-8') as f:
        arabic_strings = json.load(f)

    js_path = 'js/main.js'
    with open(js_path, 'r', encoding='utf-8') as f:
        js_content = f.read()

    match = re.search(r'const translations = (\{.*?\});', js_content, flags=re.DOTALL)
    if not match:
        print("Couldn't find translation dictionary in JS.")
        return

    dict_str = match.group(1)
    try:
        current_dict = json.loads(dict_str)
    except:
        print("Could not load dict JSON. Parsing failed. Will overwrite with fresh dict.")
        current_dict = {}

    new_dict = {}

    print(f"Translating {len(arabic_strings)} strings via Google API...")
    arabic_pattern = re.compile(r'[\u0600-\u06FF]')
    
    for i, ar_str in enumerate(arabic_strings):
        if ar_str in current_dict:
            new_dict[ar_str] = current_dict[ar_str]
            continue
            
        if not arabic_pattern.search(ar_str):
            continue
            
        clean_ar = ar_str.replace('\n', ' ').strip()
        if '${' in clean_ar or '`' in clean_ar or '<' in clean_ar:
            continue
            
        translation = translate_text(clean_ar)
        new_dict[ar_str] = translation
        time.sleep(0.05) 

    # ensure previous hardcoded translations are retained
    for k,v in current_dict.items():
        if k not in new_dict:
            new_dict[k] = v

    json_translations = json.dumps(new_dict, ensure_ascii=False, indent=4)
    new_js_content = re.sub(r'const translations = \{.*?\};', f'const translations = {json_translations};', js_content, flags=re.DOTALL)

    with open(js_path, 'w', encoding='utf-8') as f:
        f.write(new_js_content)

    print(f"Translation completed and injected. Total items: {len(new_dict)}")

if __name__ == '__main__':
    update_translations()
