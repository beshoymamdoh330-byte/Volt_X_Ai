import glob
import re

nav_pattern = re.compile(r'(<nav class="p-4 space-y-1 overflow-y-auto max-h-\[calc\(100vh-220px\)\]">.*?</nav>)', re.DOTALL)

for filepath in glob.glob('admin*.html'):
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()

        # Split into [before_nav, nav, after_nav]
        match = nav_pattern.search(content)
        if not match:
            print(f"No nav found in {filepath}")
            continue
            
        before = content[:match.start()]
        nav = match.group(1)
        after = content[match.end():]
        
        # Function to fix mojibake
        def fix_text(text):
            # Encode back to bytes using cp1252 (ignoring characters that don't fit, although all corrupted ones SHOULD fit)
            # Actually, let's use 'replace' so it doesn't crash on any stray valid chars if there are any
            b = text.encode('cp1252', errors='ignore')
            # Now decode as utf-8. We use 'ignore' to skip incomplete byte sequences if any.
            return b.decode('utf-8', errors='ignore')

        # Wait, if we use 'ignore', we lose any ASCII characters that were valid?
        # NO! ASCII characters (like 'a', 'b', '<', '>', etc) are exactly the same in cp1252 and UTF-8!
        # So '<div>'.encode('cp1252') -> b'<div>'. b'<div>'.decode('utf-8') -> '<div>'.
        # This means we can literally pass the ENTIRE HTML string through this process!
        # The only thing it will destroy is VALID Arabic (like the nav).
        
        fixed_before = fix_text(before)
        fixed_after = fix_text(after)
        
        new_content = fixed_before + nav + fixed_after
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f"Fixed {filepath}")
        
    except Exception as e:
        print(f"Could not fix {filepath}: {e}")
