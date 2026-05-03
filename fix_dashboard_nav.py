import glob
import os
import re

nav_html = """    <nav class="p-4 space-y-1 overflow-y-auto max-h-[calc(100vh-220px)]">
      <a href="dashboard.html" class="flex items-center gap-3 px-4 py-3 rounded-xl transition-all text-gray-300 hover:bg-[oklch(0.2_0.02_250)] hover:text-white">
        <i class="fa-solid fa-table-columns w-5 h-5 text-center"></i>
        <span class="flex-1">الرئيسية</span>
      </a>
      <a href="dashboard_devices.html" class="flex items-center gap-3 px-4 py-3 rounded-xl transition-all text-gray-300 hover:bg-[oklch(0.2_0.02_250)] hover:text-white">
        <i class="fa-solid fa-wifi w-5 h-5 text-center"></i>
        <span class="flex-1">الأجهزة الذكية</span>
        <i class="fa-solid fa-crown w-3.5 h-3.5 text-amber-400"></i>
      </a>
      <a href="dashboard_billing.html" class="flex items-center gap-3 px-4 py-3 rounded-xl transition-all text-gray-300 hover:bg-[oklch(0.2_0.02_250)] hover:text-white">
        <i class="fa-solid fa-wallet w-5 h-5 text-center"></i>
        <span class="flex-1">الفواتير</span>
      </a>
      <a href="dashboard_rewards.html" class="flex items-center gap-3 px-4 py-3 rounded-xl transition-all text-gray-300 hover:bg-[oklch(0.2_0.02_250)] hover:text-white">
        <i class="fa-solid fa-trophy w-5 h-5 text-center"></i>
        <span class="flex-1">المكافآت</span>
      </a>
      <a href="dashboard_ai.html" class="flex items-center gap-3 px-4 py-3 rounded-xl transition-all text-gray-300 hover:bg-[oklch(0.2_0.02_250)] hover:text-white">
        <i class="fa-solid fa-wand-magic-sparkles w-5 h-5 text-center"></i>
        <span class="flex-1">الذكاء الاصطناعي</span>
      </a>
      <a href="dashboard_medical.html" class="flex items-center gap-3 px-4 py-3 rounded-xl transition-all text-gray-300 hover:bg-[oklch(0.2_0.02_250)] hover:text-white">
        <i class="fa-solid fa-stethoscope w-5 h-5 text-center"></i>
        <span class="flex-1">الاستثناءات الطبية</span>
      </a>
      <a href="dashboard_neighbors.html" class="flex items-center gap-3 px-4 py-3 rounded-xl transition-all text-gray-300 hover:bg-[oklch(0.2_0.02_250)] hover:text-white">
        <i class="fa-solid fa-users w-5 h-5 text-center"></i>
        <span class="flex-1">مقارنة بالجيران</span>
        <i class="fa-solid fa-crown w-3.5 h-3.5 text-amber-400"></i>
      </a>
      <a href="dashboard_solar.html" class="flex items-center gap-3 px-4 py-3 rounded-xl transition-all text-gray-300 hover:bg-[oklch(0.2_0.02_250)] hover:text-white">
        <i class="fa-solid fa-sun w-5 h-5 text-center"></i>
        <span class="flex-1">الطاقة الشمسية</span>
        <i class="fa-solid fa-crown w-3.5 h-3.5 text-amber-400"></i>
      </a>
      <a href="dashboard_settings.html" class="flex items-center gap-3 px-4 py-3 rounded-xl transition-all text-gray-300 hover:bg-[oklch(0.2_0.02_250)] hover:text-white">
        <i class="fa-solid fa-gear w-5 h-5 text-center"></i>
        <span class="flex-1">الإعدادات</span>
      </a>
    </nav>"""

pattern = re.compile(r'<nav class="p-4 space-y-1 overflow-y-auto max-h-\[calc\(100vh-220px\)\]">.*?</nav>', re.DOTALL)

for filepath in glob.glob('dashboard*.html'):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    new_content = pattern.sub(nav_html, content)
    
    # Active state
    filename = os.path.basename(filepath)
    active_pattern = re.compile(r'href="' + re.escape(filename) + r'" class="([^"]*)text-gray-300 hover:bg-\[oklch\(0\.2_0\.02_250\)\] hover:text-white')
    new_content = active_pattern.sub(r'href="' + filename + r'" class="\1bg-gradient-electric text-black shadow-glow font-bold', new_content)
    
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(new_content)

print("Done")
