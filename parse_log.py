import re
import os

log_path = r'C:\Users\elfryooz\.gemini\antigravity\brain\6eeba14c-c627-4000-b1b3-e4c090b8d908\.system_generated\logs\overview.txt'

with open(log_path, 'r', encoding='utf-8', errors='ignore') as f:
    log_content = f.read()

files_to_restore = [
    'admin.html',
    'admin_analytics.html',
    'admin_billing.html',
    'admin_forecast.html',
    'admin_fraud.html',
    'admin_medical.html',
    'admin_messages.html'
]

for file in files_to_restore:
    # Find all tool calls targeting this file
    # We look for "TargetFile":"e:\\watt-wise-leader-main(2)\\watt-wise-leader-main\\voltx-ai-vanilla\\{file}"
    # and extract ReplacementContent
    pattern = re.compile(rf'TargetFile[^"]*"e:\\\\watt-wise-leader-main\(2\)\\\\watt-wise-leader-main\\\\voltx-ai-vanilla\\\\{file}".*?ReplacementContent[^"]*"(.*?)"}}', re.DOTALL)
    matches = pattern.findall(log_content)
    if matches:
        print(f"Found {len(matches)} replacement contents for {file}")
        # We can't just apply replacements without context.
        # But wait! For admin.html, it was write_to_file!
        
    write_pattern = re.compile(rf'TargetFile[^"]*"e:\\\\watt-wise-leader-main\(2\)\\\\watt-wise-leader-main\\\\voltx-ai-vanilla\\\\{file}".*?CodeContent[^"]*"(.*?)"}}', re.DOTALL)
    write_matches = write_pattern.findall(log_content)
    if write_matches:
        print(f"Found {len(write_matches)} write contents for {file}")

