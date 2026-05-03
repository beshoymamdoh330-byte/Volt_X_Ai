import glob
import os
import re

nav_html = """    <nav class="p-4 space-y-1 overflow-y-auto max-h-[calc(100vh-220px)]">
      <a href="admin.html" class="flex items-center gap-3 px-4 py-3 rounded-xl transition-all text-gray-300 hover:bg-[oklch(0.2_0.02_250)] hover:text-white">
        <i class="fa-solid fa-gauge-high w-5 h-5 text-center text-[#38bdf8]"></i>
        <span class="flex-1">الرئيسية (لوحة التحكم)</span>
      </a>
      <a href="admin_analytics.html" class="flex items-center gap-3 px-4 py-3 rounded-xl transition-all text-gray-300 hover:bg-[oklch(0.2_0.02_250)] hover:text-white">
        <i class="fa-solid fa-chart-line w-5 h-5 text-center text-amber-400"></i>
        <span class="flex-1">التحليلات والمؤشرات</span>
      </a>
      <a href="admin_forecast.html" class="flex items-center gap-3 px-4 py-3 rounded-xl transition-all text-gray-300 hover:bg-[oklch(0.2_0.02_250)] hover:text-white">
        <i class="fa-solid fa-bolt w-5 h-5 text-center text-green-400"></i>
        <span class="flex-1">التنبؤ بالأحمال</span>
      </a>
      <a href="admin_billing.html" class="flex items-center gap-3 px-4 py-3 rounded-xl transition-all text-gray-300 hover:bg-[oklch(0.2_0.02_250)] hover:text-white">
        <i class="fa-solid fa-money-bill-wave w-5 h-5 text-center text-[#38bdf8]"></i>
        <span class="flex-1">التحصيل والماليات</span>
      </a>
      <a href="admin_fraud.html" class="flex items-center gap-3 px-4 py-3 rounded-xl transition-all text-gray-300 hover:bg-[oklch(0.2_0.02_250)] hover:text-white">
        <i class="fa-solid fa-triangle-exclamation w-5 h-5 text-center text-destructive"></i>
        <span class="flex-1">بلاغات التلاعب (Fraud)</span>
      </a>
      <a href="admin_medical.html" class="flex items-center gap-3 px-4 py-3 rounded-xl transition-all text-gray-300 hover:bg-[oklch(0.2_0.02_250)] hover:text-white">
        <i class="fa-solid fa-file-medical w-5 h-5 text-center text-[#38bdf8]"></i>
        <span class="flex-1">الحالات الطبية</span>
      </a>
      <a href="admin_messages.html" class="flex items-center gap-3 px-4 py-3 rounded-xl transition-all text-gray-300 hover:bg-[oklch(0.2_0.02_250)] hover:text-white">
        <i class="fa-solid fa-envelope w-5 h-5 text-center text-[#38bdf8]"></i>
        <span class="flex-1">التواصل الجماعي</span>
      </a>
    </nav>"""

pattern = re.compile(r'<nav class="p-4 space-y-1 overflow-y-auto max-h-\[calc\(100vh-220px\)\]">.*?</nav>', re.DOTALL)

for filepath in glob.glob('admin*.html'):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    new_content = pattern.sub(nav_html, content)
    
    # Active state
    filename = os.path.basename(filepath)
    active_pattern = re.compile(r'href="' + re.escape(filename) + r'" class="([^"]*)text-gray-300 hover:bg-\[oklch\(0\.2_0\.02_250\)\] hover:text-white')
    new_content = active_pattern.sub(r'href="' + filename + r'" class="\1bg-[oklch(0.2_0.02_250)] text-white shadow-elegant font-bold border border-border', new_content)
    
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(new_content)

print("Done")
