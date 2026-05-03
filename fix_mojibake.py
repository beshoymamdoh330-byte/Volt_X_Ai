import glob
import re

def fix_match(match):
    text = match.group(0)
    try:
        # PowerShell usually reads as windows-1252 or cp1252 and writes as utf-8
        return text.encode('cp1252').decode('utf-8')
    except:
        return text

# A regex that matches sequences of typical mojibake characters
# We look for characters in the Latin-1 Supplement range that are heavily used in Arabic UTF-8 (C0-DF, 80-BF)
mojibake_pattern = re.compile(r'[\xc2-\xdf][\x80-\xbf]')

for filepath in glob.glob('admin*.html'):
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Remove BOM if present
        if content.startswith('\ufeff'):
            content = content[1:]
            
        # The text actually looks like "Ø§Ù„Ø±Ø¦ÙŠØ³ÙŠØ©" which are characters from the ISO-8859-1 or cp1252 space
        # Let's match any sequence of characters that are not ASCII and not valid Arabic letters
        # Actually, let's just match sequences of characters in the range 0x80 - 0xFF
        pattern2 = re.compile(r'[\x80-\xff]+')
        
        def fix_match2(match):
            text = match.group(0)
            # If it's already valid Arabic, it will fail to encode to cp1252 (or it will encode and decode to garbage)
            # Wait, valid Arabic chars are > 0x0600, so they don't match [\x80-\xff]!
            # The regex [\x80-\xff]+ will ONLY match the mojibake chars (which are in the 128-255 range).
            try:
                fixed = text.encode('cp1252').decode('utf-8')
                return fixed
            except:
                return text

        new_content = pattern2.sub(fix_match2, content)
        
        if new_content != content:
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(new_content)
            print(f"Fixed {filepath}")
        else:
            print(f"No changes for {filepath}")
            
    except Exception as e:
        print(f"Could not read {filepath}: {e}")
