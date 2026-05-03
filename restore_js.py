import re
import os

log_path = r'C:\Users\elfryooz\.gemini\antigravity\brain\6eeba14c-c627-4000-b1b3-e4c090b8d908\.system_generated\logs\overview.txt'

with open(log_path, 'r', encoding='utf-8', errors='ignore') as f:
    log_content = f.read()

files = [
    'admin_analytics.html',
    'admin_billing.html',
    'admin_forecast.html',
    'admin_fraud.html',
    'admin_medical.html',
    'admin_messages.html'
]

# We want to extract <script>...</script> from the original HTML that was generated in the overview.txt
# Since overview.txt is massive and contains JSON-like strings, we can just search for `<script>` blocks in the last tool call for each file.

for file in files:
    # Find all mentions of the file in the log
    # The file could be created using write_to_file or replaced using replace_file_content
    # Let's just find the last occurrence of the `<script>` tag that was injected for this file.
    
    # Actually, a simpler way is to find the last time `CodeContent` or `ReplacementContent` was used with this filename
    pattern = re.compile(rf'TargetFile[^"]*"e:\\\\watt-wise-leader-main\(2\)\\\\watt-wise-leader-main\\\\voltx-ai-vanilla\\\\{file}".*?(?:CodeContent|ReplacementContent)[^"]*"(.*?)"}}', re.DOTALL)
    matches = pattern.findall(log_content)
    
    if matches:
        # Get the LAST match
        last_content = matches[-1]
        
        # In overview.txt, the string is escaped JSON string, so `\n` is literal `\n`, `\"` is `\"`
        last_content = last_content.replace('\\n', '\n').replace('\\"', '"').replace('\\\\', '\\')
        
        # Find the <script> block
        # Some files might have multiple <script> blocks (e.g. Chart.js import). We want the one that is NOT chart.js
        script_matches = re.findall(r'(<script>\s*const.*?)</script>', last_content, re.DOTALL | re.IGNORECASE)
        if not script_matches:
            script_matches = re.findall(r'(<script>.*?</script>)', last_content, re.DOTALL | re.IGNORECASE)
        
        js_to_inject = ""
        for s in script_matches:
            if "tailwind.config" not in s and "src=" not in s:
                # We found the logic script!
                js_to_inject = s
                break
        
        if js_to_inject:
            # Append it to the file
            with open(file, 'a', encoding='utf-8') as f:
                f.write(f"\n{js_to_inject}\n")
            print(f"Restored JS for {file}")
        else:
            print(f"No JS found for {file}")
    else:
        print(f"No match found for {file}")

