import re

html_path = 'dashboard_devices.html'
with open(html_path, 'r', encoding='utf-8') as f:
    content = f.read()

# Fix opacity-0 in mapView
content = re.sub(r'id="mapView" class="hidden opacity-0', 'id="mapView" class="hidden opacity-100', content)

# I also need to make sure gridView is opacity-100 when map is hidden
content = re.sub(r'id="gridView" class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-6 transition-opacity duration-300"', 'id="gridView" class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-6 transition-opacity duration-300 opacity-100"', content)

with open(html_path, 'w', encoding='utf-8') as f:
    f.write(content)

print("Map View Visibility Fixed.")
