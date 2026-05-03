import glob
import re
import os

for filepath in glob.glob('*.html'):
    if filepath == 'index.html':
        continue
        
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
            
        if 'src="js/db.js"' in content:
            continue
            
        new_content = re.sub(r'(<script src="js/main\.js"></script>)', r'<script src="js/db.js"></script>\n  \1', content)
        
        if new_content != content:
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(new_content)
            print(f"Added db.js to {filepath}")
            
    except Exception as e:
        print(f"Error {filepath}: {e}")
