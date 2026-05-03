import glob
import re

theme_btn = """        <button class="p-2.5 rounded-xl hover:bg-[oklch(0.2_0.02_250)] transition theme-toggle-btn" title="Theme">
          <i class="fa-solid fa-moon text-xl text-gray-300"></i>
        </button>
"""

# Let's target the language button and insert the theme button before it
pattern = re.compile(r'(<button[^>]*title="Language">)', re.IGNORECASE)

for filepath in glob.glob('*.html'):
    # skip login, index, onboarding
    if filepath in ['login.html', 'index.html', 'onboarding.html']:
        continue
        
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
            
        if 'title="Theme"' in content:
            continue
            
        new_content = pattern.sub(theme_btn + r'\1', content)
        
        if new_content != content:
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(new_content)
            print(f"Added Theme button to {filepath}")
            
    except Exception as e:
        print(f"Error {filepath}: {e}")
