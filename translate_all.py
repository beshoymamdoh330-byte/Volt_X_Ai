import json
import re
import time
from googletrans import Translator

def update_translations():
    # 1. Load Arabic Strings
    with open('arabic_strings.json', 'r', encoding='utf-8') as f:
        arabic_strings = json.load(f)

    # 2. Extract current JS dictionary
    js_path = 'js/main.js'
    with open(js_path, 'r', encoding='utf-8') as f:
        js_content = f.read()

    match = re.search(r'  const translations = (\{.*?\n  \});', js_content, flags=re.DOTALL)
    if not match:
        print("Couldn't find translation dictionary in JS.")
        return

    dict_str = match.group(1)
    # Safely evaluate JS dict to Python dict if possible, but since it's JSON formatted we can try json.loads
    try:
        current_dict = json.loads(dict_str)
    except Exception as e:
        print("Failed to parse JS dict as JSON, doing manual fallback. Error:", e)
        # It's better to just translate all 460 and rebuild it
        current_dict = {}

    translator = Translator()
    new_dict = {}

    print(f"Translating {len(arabic_strings)} strings...")
    
    # We will do batch translations
    for i, ar_str in enumerate(arabic_strings):
        if ar_str in current_dict:
            new_dict[ar_str] = current_dict[ar_str]
        else:
            try:
                # Basic cleanup
                clean_ar = ar_str.replace('\n', ' ').strip()
                translation = translator.translate(clean_ar, src='ar', dest='en').text
                new_dict[ar_str] = translation
                print(f"Translated: {clean_ar} -> {translation}")
            except Exception as e:
                print(f"Error translating: {ar_str} - {e}")
                new_dict[ar_str] = ar_str # Fallback to original

    # Convert back to JSON and inject
    json_translations = json.dumps(new_dict, ensure_ascii=False, indent=4)
    new_js_content = re.sub(r'  const translations = \{.*?\n  \};', f'  const translations = {json_translations};', js_content, flags=re.DOTALL)

    with open(js_path, 'w', encoding='utf-8') as f:
        f.write(new_js_content)

    print("Translation completed and injected.")

if __name__ == '__main__':
    update_translations()
