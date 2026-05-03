import os

# Base layout for all Admin pages
def get_base(title, inner_html, active_file):
    sidebar = f"""
  <!-- Admin Sidebar -->
  <aside id="sidebar" class="fixed lg:static inset-y-0 right-0 z-50 w-72 bg-[oklch(0.12_0.01_250)] border-l border-border transform transition-transform translate-x-full lg:translate-x-0">
    <div class="p-5 border-b border-border flex items-center justify-between">
      <a href="index.html" class="flex items-center gap-3">
        <div class="w-10 h-10 rounded-xl bg-gradient-electric flex items-center justify-center shadow-glow animate-pulse-glow">
          <i class="fa-solid fa-bolt text-black text-xl"></i>
        </div>
        <div>
          <h1 class="font-display font-black text-lg leading-none">Volt x AI <span class="text-xs text-destructive">إدارة</span></h1>
          <p class="text-xs text-gray-400 mt-1">الشبكة القومية</p>
        </div>
      </a>
      <button onclick="toggleSidebar()" class="lg:hidden p-2 -m-2 text-gray-400">
        <i class="fa-solid fa-xmark text-xl"></i>
      </button>
    </div>

    <nav class="p-4 space-y-1 overflow-y-auto max-h-[calc(100vh-220px)]">
      <a href="admin.html" class="flex items-center gap-3 px-4 py-3 rounded-xl transition-all {'bg-[oklch(0.2_0.02_250)] text-white shadow-elegant font-bold border border-border' if active_file == 'admin.html' else 'text-gray-300 hover:bg-[oklch(0.2_0.02_250)] hover:text-white'}">
        <i class="fa-solid fa-gauge-high w-5 h-5 text-center text-[#38bdf8]"></i>
        <span class="flex-1">الرئيسية (لوحة التحكم)</span>
      </a>
      <a href="admin_analytics.html" class="flex items-center gap-3 px-4 py-3 rounded-xl transition-all {'bg-[oklch(0.2_0.02_250)] text-white shadow-elegant font-bold border border-border' if active_file == 'admin_analytics.html' else 'text-gray-300 hover:bg-[oklch(0.2_0.02_250)] hover:text-white'}">
        <i class="fa-solid fa-chart-line w-5 h-5 text-center text-amber-400"></i>
        <span class="flex-1">التحليلات والمؤشرات</span>
      </a>
      <a href="admin_forecast.html" class="flex items-center gap-3 px-4 py-3 rounded-xl transition-all {'bg-[oklch(0.2_0.02_250)] text-white shadow-elegant font-bold border border-border' if active_file == 'admin_forecast.html' else 'text-gray-300 hover:bg-[oklch(0.2_0.02_250)] hover:text-white'}">
        <i class="fa-solid fa-bolt w-5 h-5 text-center text-green-400"></i>
        <span class="flex-1">التنبؤ بالأحمال</span>
      </a>
      <a href="admin_billing.html" class="flex items-center gap-3 px-4 py-3 rounded-xl transition-all {'bg-[oklch(0.2_0.02_250)] text-white shadow-elegant font-bold border border-border' if active_file == 'admin_billing.html' else 'text-gray-300 hover:bg-[oklch(0.2_0.02_250)] hover:text-white'}">
        <i class="fa-solid fa-money-bill-wave w-5 h-5 text-center text-[#38bdf8]"></i>
        <span class="flex-1">التحصيل والماليات</span>
      </a>
      <a href="admin_fraud.html" class="flex items-center gap-3 px-4 py-3 rounded-xl transition-all {'bg-[oklch(0.2_0.02_250)] text-white shadow-elegant font-bold border border-border' if active_file == 'admin_fraud.html' else 'text-gray-300 hover:bg-[oklch(0.2_0.02_250)] hover:text-white'}">
        <i class="fa-solid fa-triangle-exclamation w-5 h-5 text-center text-destructive"></i>
        <span class="flex-1">بلاغات التلاعب (Fraud)</span>
      </a>
      <a href="admin_medical.html" class="flex items-center gap-3 px-4 py-3 rounded-xl transition-all {'bg-[oklch(0.2_0.02_250)] text-white shadow-elegant font-bold border border-border' if active_file == 'admin_medical.html' else 'text-gray-300 hover:bg-[oklch(0.2_0.02_250)] hover:text-white'}">
        <i class="fa-solid fa-file-medical w-5 h-5 text-center text-[#38bdf8]"></i>
        <span class="flex-1">الحالات الطبية</span>
      </a>
      <a href="admin_messages.html" class="flex items-center gap-3 px-4 py-3 rounded-xl transition-all {'bg-[oklch(0.2_0.02_250)] text-white shadow-elegant font-bold border border-border' if active_file == 'admin_messages.html' else 'text-gray-300 hover:bg-[oklch(0.2_0.02_250)] hover:text-white'}">
        <i class="fa-solid fa-envelope w-5 h-5 text-center text-[#38bdf8]"></i>
        <span class="flex-1">التواصل الجماعي</span>
      </a>
    </nav>

    <div class="absolute bottom-0 inset-x-0 p-4 border-t border-border bg-[oklch(0.12_0.01_250)]">
      <div class="flex items-center gap-3 mb-3 px-2">
        <div class="w-10 h-10 rounded-full bg-destructive/20 flex items-center justify-center font-bold text-destructive">
          <i class="fa-solid fa-shield-halved"></i>
        </div>
        <div class="flex-1 min-w-0">
          <p class="font-bold text-sm truncate">مدير النظام</p>
          <p class="text-xs text-destructive">صلاحيات كاملة</p>
        </div>
      </div>
      <button onclick="window.location.href='login.html'" class="w-full flex items-center gap-2 px-4 py-2 rounded-lg text-sm hover:bg-destructive/10 hover:text-destructive transition text-gray-300">
        <i class="fa-solid fa-arrow-right-from-bracket w-4 h-4 text-center"></i>
        تسجيل الخروج
      </button>
    </div>
  </aside>
"""

    return f"""<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title}</title>
  
  <script src="https://cdn.tailwindcss.com"></script>
  <script>
    tailwind.config = {{
      theme: {{
        extend: {{
          colors: {{
            primary: "var(--primary)",
            "primary-foreground": "var(--primary-foreground)",
            card: "var(--card)",
            muted: "var(--muted)",
            "muted-foreground": "var(--muted-foreground)",
            border: "var(--border)",
            input: "var(--input)",
            destructive: "oklch(0.7 0.22 25)",
            warning: "oklch(0.85 0.18 90)",
            electric: "var(--primary)",
            accent: "var(--accent)"
          }},
          fontFamily: {{
            display: "var(--font-display)",
            body: "var(--font-body)",
          }}
        }}
      }}
    }}
  </script>
  
  <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.min.css">
  <link rel="stylesheet" href="css/style.css">
  
  <!-- Chart.js for analytics & forecast pages -->
  <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
</head>
<body class="bg-gradient-hero text-white min-h-screen flex">

{sidebar}

  <!-- Overlay -->
  <div id="sidebarOverlay" class="lg:hidden fixed inset-0 bg-black/60 z-40 backdrop-blur-sm hidden" onclick="toggleSidebar()"></div>

  <!-- Main Content -->
  <main class="flex-1 min-w-0 flex flex-col h-screen overflow-y-auto">
    
    <!-- Topbar -->
    <header class="sticky top-0 z-30 glass border-b border-border px-4 py-3 flex items-center justify-between gap-2">
      <a href="admin.html" class="flex items-center gap-2 lg:hidden">
        <div class="w-9 h-9 rounded-lg bg-gradient-electric flex items-center justify-center shadow-glow">
          <i class="fa-solid fa-bolt text-black"></i>
        </div>
        <div class="leading-tight">
          <p class="font-display font-black text-base">إدارة Volt</p>
        </div>
      </a>

      <div class="hidden lg:block flex-1"></div>

      <div class="flex items-center gap-1">
        <button class="p-2.5 rounded-xl hover:bg-[oklch(0.2_0.02_250)] transition" title="Language">
          <span class="font-bold text-sm text-gray-300">EN</span>
        </button>
        <button onclick="toggleSidebar()" class="lg:hidden p-2.5 rounded-xl hover:bg-[oklch(0.2_0.02_250)] transition">
          <i class="fa-solid fa-bars text-xl text-gray-300"></i>
        </button>
      </div>
    </header>

    <!-- Page Content -->
    <div class="p-4 lg:p-8 pb-28 lg:pb-8 space-y-6 max-w-7xl mx-auto w-full">
{inner_html}
    </div>
  </main>

  <script src="js/main.js"></script>
  <script>
    const sidebar = document.getElementById('sidebar');
    const overlay = document.getElementById('sidebarOverlay');
    
    function toggleSidebar() {{
      sidebar.classList.toggle('translate-x-full');
      overlay.classList.toggle('hidden');
    }}
  </script>
</body>
</html>
"""

# HTML Contents for each file:

admin_html = """
      <div>
        <h1 class="text-3xl md:text-4xl font-display font-black">نظرة عامة على المنظومة</h1>
        <p class="text-gray-400 mt-1">مؤشرات لحظية لاتخاذ القرار الحكومي</p>
      </div>

      <div class="grid sm:grid-cols-3 gap-4">
        <div class="glass p-5 rounded-2xl border-l-4 border-amber-400">
          <div class="flex items-center justify-between mb-4">
            <div class="p-2.5 rounded-xl bg-amber-400/10 text-amber-400">
              <i class="fa-solid fa-bolt text-xl"></i>
            </div>
            <span class="text-xs font-bold text-amber-400 px-2 py-1 rounded-full bg-amber-400/10">ذروة محتملة 7م</span>
          </div>
          <div>
            <p class="text-sm text-gray-400 mb-1">استهلاك الشبكة الآن</p>
            <div class="flex items-baseline gap-1">
              <span class="text-3xl font-display font-black">18.2</span>
              <span class="text-sm text-gray-400">GW</span>
            </div>
          </div>
        </div>

        <div class="glass p-5 rounded-2xl border-l-4 border-[#38bdf8]">
          <div class="flex items-center justify-between mb-4">
            <div class="p-2.5 rounded-xl bg-[#38bdf8]/10 text-[#38bdf8]">
              <i class="fa-solid fa-sack-dollar text-xl"></i>
            </div>
            <span class="text-xs font-bold text-[#38bdf8] px-2 py-1 rounded-full bg-[#38bdf8]/10">↑ 8% YoY</span>
          </div>
          <div>
            <p class="text-sm text-gray-400 mb-1">إيرادات الشهر</p>
            <div class="flex items-baseline gap-1">
              <span class="text-3xl font-display font-black">842M</span>
              <span class="text-sm text-gray-400">ج.م</span>
            </div>
          </div>
        </div>

        <div class="glass p-5 rounded-2xl border-l-4 border-destructive">
          <div class="flex items-center justify-between mb-4">
            <div class="p-2.5 rounded-xl bg-destructive/10 text-destructive">
              <i class="fa-solid fa-triangle-exclamation text-xl"></i>
            </div>
            <span class="text-xs font-bold text-destructive px-2 py-1 rounded-full bg-destructive/10">قيد المراجعة</span>
          </div>
          <div>
            <p class="text-sm text-gray-400 mb-1">بلاغات تلاعب</p>
            <div class="flex items-baseline gap-1">
              <span class="text-3xl font-display font-black">312</span>
            </div>
          </div>
        </div>
      </div>

      <div class="glass rounded-3xl p-6">
        <div class="flex items-center justify-between mb-6">
          <div>
            <h2 class="font-display font-bold text-xl flex items-center gap-2">
              <i class="fa-solid fa-gauge-high text-[#38bdf8]"></i> مؤشر تفاصيل السعات
            </h2>
            <p class="text-sm text-gray-400 mt-1">الحمل الحالي مقابل السعة الكلية للشبكة</p>
          </div>
          <div class="px-4 py-2 rounded-full bg-amber-400/15 text-amber-400 font-bold text-sm border border-amber-400/30">
            مرتفع
          </div>
        </div>

        <div class="space-y-4">
          <div class="flex items-end justify-between">
            <div>
              <p class="text-xs text-gray-400">الحمل الحالي</p>
              <p class="text-4xl md:text-5xl font-display font-black text-white">
                18.2
                <span class="text-lg text-gray-400 mr-2">GW</span>
              </p>
            </div>
            <div class="text-left">
              <p class="text-xs text-gray-400">السعة الكلية</p>
              <p class="text-2xl font-display font-bold text-gray-400">26 GW</p>
            </div>
          </div>

          <div class="relative h-6 rounded-full bg-[oklch(0.2_0.02_250)] overflow-hidden">
            <div class="h-full rounded-full bg-gradient-to-r from-amber-400 to-amber-500/70 shadow-glow transition-all duration-1000 ease-out w-[70%]"></div>
            <div class="absolute inset-0 flex items-center justify-center text-xs font-bold text-white">70%</div>
          </div>

          <div class="grid sm:grid-cols-3 gap-3 pt-2">
            <div class="p-3 rounded-xl bg-amber-400/10 border border-amber-400/30">
              <p class="text-xs text-gray-400">السعة المتاحة</p>
              <p class="text-2xl font-display font-black text-amber-400">7.8 GW</p>
            </div>
            <div class="p-3 rounded-xl bg-destructive/10 border border-destructive/30">
              <p class="text-xs text-gray-400">ذروة متوقعة</p>
              <p class="text-2xl font-display font-black text-destructive">22.4 GW</p>
            </div>
            <div class="p-3 rounded-xl bg-[#38bdf8]/10 border border-[#38bdf8]/30">
              <p class="text-xs text-gray-400">احتياطي تشغيلي</p>
              <p class="text-2xl font-display font-black text-[#38bdf8]">3.6 GW</p>
            </div>
          </div>
        </div>
      </div>

      <div class="grid lg:grid-cols-2 gap-6">
        <div class="glass rounded-3xl p-6">
          <h3 class="font-display font-bold text-xl mb-4 flex items-center gap-2">
            <i class="fa-solid fa-arrow-trend-up text-amber-400"></i> تحليلات سريعة
          </h3>
          <div class="space-y-3">
            <div class="flex items-center justify-between p-3 rounded-xl bg-[oklch(0.2_0.02_250)/0.5]">
              <span class="text-sm text-gray-400">أعلى وقت ذروة</span>
              <span class="font-display font-black text-destructive">7م – 9م</span>
            </div>
            <div class="flex items-center justify-between p-3 rounded-xl bg-[oklch(0.2_0.02_250)/0.5]">
              <span class="text-sm text-gray-400">متوسط التوفير الوطني</span>
              <span class="font-display font-black text-[#38bdf8]">+18.4%</span>
            </div>
            <div class="flex items-center justify-between p-3 rounded-xl bg-[oklch(0.2_0.02_250)/0.5]">
              <span class="text-sm text-gray-400">كفاءة الشبكة</span>
              <span class="font-display font-black text-amber-400">94.2%</span>
            </div>
          </div>
        </div>

        <div class="glass rounded-3xl p-6">
          <h3 class="font-display font-bold text-xl mb-4">📢 إجراءات مقترحة</h3>
          <div class="space-y-3">
            <div class="p-4 rounded-xl bg-amber-400/10 border border-amber-400/30">
              <p class="font-bold mb-1">⚠️ خطر زيادة الحمل</p>
              <p class="text-sm text-gray-400">السعة المستخدمة تقترب من 70%. أرسل تنبيه ترشيد جماعي.</p>
            </div>
            <div class="p-4 rounded-xl bg-[#38bdf8]/10 border border-[#38bdf8]/30">
              <p class="font-bold mb-1">🎉 احتفاء بالموفرين</p>
              <p class="text-sm text-gray-400">12,400 مستخدم وصلوا لمستوى "خبير" — أرسل لهم مكافأة.</p>
            </div>
          </div>
        </div>
      </div>
"""

with open('admin.html', 'w', encoding='utf-8') as f:
    f.write(get_base('لوحة تحكم الإدارة — Volt x AI', admin_html, 'admin.html'))

print("Generated admin.html")
