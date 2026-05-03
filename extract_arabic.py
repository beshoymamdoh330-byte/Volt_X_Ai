import glob
import re
import json

arabic_pattern = re.compile(r'[\u0600-\u06FF\s]+')

all_arabic_strings = set()

for filepath in glob.glob('*.html'):
    if filepath == 'index.html':
        continue # Ignore index if it's just a redirect or not needed, wait, let's include all.
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
        
    # We want to extract text inside HTML tags.
    # A simple way is to find all text between > and <
    texts = re.findall(r'>([^<]+)<', content)
    for text in texts:
        text = text.strip()
        # If it contains Arabic characters
        if arabic_pattern.search(text) and len(text) > 1:
            # Clean up newlines and extra spaces
            clean_text = re.sub(r'\s+', ' ', text).strip()
            if clean_text:
                all_arabic_strings.add(clean_text)
                
    # Also find placeholders
    placeholders = re.findall(r'placeholder="([^"]+)"', content)
    for p in placeholders:
        if arabic_pattern.search(p):
            all_arabic_strings.add(p.strip())

with open('arabic_strings.json', 'w', encoding='utf-8') as f:
    json.dump(list(all_arabic_strings), f, ensure_ascii=False, indent=2)

print(f"Extracted {len(all_arabic_strings)} Arabic strings.")
