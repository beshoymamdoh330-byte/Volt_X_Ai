import os
from gen_admin import get_base

admin_analytics_html = """
      <div class="space-y-6 max-w-7xl mx-auto w-full">
        <div>
          <h1 class="text-3xl md:text-4xl font-display font-black flex items-center gap-3">
            <i class="fa-solid fa-chart-line text-amber-400"></i> تحليلات ومؤشرات الأداء
          </h1>
          <p class="text-gray-400 mt-1">مراقبة الشبكة، الإيرادات، وسلوك المستهلكين</p>
        </div>

        <div class="grid grid-cols-2 md:grid-cols-4 gap-3">
          <div class="glass rounded-2xl p-4">
            <div class="text-2xl mb-1">⚡</div>
            <p class="text-xs text-gray-400">إجمالي الاستهلاك اليوم</p>
            <p class="text-2xl font-display font-black mt-1">412 <span class="text-xs text-gray-400 font-bold">GWh</span></p>
          </div>
          <div class="glass rounded-2xl p-4">
            <div class="text-2xl mb-1">📉</div>
            <p class="text-xs text-gray-400">معدل الفقد (Technical Loss)</p>
            <p class="text-2xl font-display font-black text-amber-400 mt-1">11.4%</p>
            <p class="text-xs text-green-400 mt-1">↓ 0.2% تحسن عن أمس</p>
          </div>
          <div class="glass rounded-2xl p-4">
            <div class="text-2xl mb-1">🔥</div>
            <p class="text-xs text-gray-400">الحمل الذروي المتوقع</p>
            <p class="text-2xl font-display font-black text-destructive mt-1">21.8 <span class="text-xs text-gray-400 font-bold">GW</span></p>
            <p class="text-xs text-gray-400 mt-1">7:00 مساءً</p>
          </div>
          <div class="glass rounded-2xl p-4">
            <div class="text-2xl mb-1">👥</div>
            <p class="text-xs text-gray-400">المستخدمون النشطون</p>
            <p class="text-2xl font-display font-black text-[#38bdf8] mt-1">8.2M</p>
          </div>
        </div>

        <div class="grid lg:grid-cols-3 gap-6">
          <div class="lg:col-span-2 glass rounded-3xl p-6">
            <h2 class="font-display font-bold text-xl mb-6">منحنى الأحمال اليومي (مقارنة)</h2>
            <div class="relative h-[300px] w-full">
              <canvas id="loadChart"></canvas>
            </div>
            <div class="mt-4 flex justify-center gap-6">
              <div class="flex items-center gap-2">
                <span class="w-3 h-3 rounded-full bg-amber-400"></span>
                <span class="text-sm text-gray-400">اليوم</span>
              </div>
              <div class="flex items-center gap-2">
                <span class="w-3 h-3 rounded-full bg-[oklch(0.3_0.02_250)]"></span>
                <span class="text-sm text-gray-400">الأمس</span>
              </div>
            </div>
          </div>
          
          <div class="glass rounded-3xl p-6 flex flex-col">
            <h2 class="font-display font-bold text-xl mb-6">توزيع الفئات</h2>
            <div class="flex-1 flex items-center justify-center relative min-h-[200px]">
              <canvas id="categoryChart"></canvas>
            </div>
          </div>
        </div>
      </div>
"""

admin_billing_html = """
      <div class="space-y-6 max-w-7xl mx-auto w-full">
        <div>
          <h1 class="text-3xl md:text-4xl font-display font-black flex items-center gap-3">
            <i class="fa-solid fa-money-bill-wave text-[#38bdf8]"></i> متابعة التحصيل والماليات
          </h1>
          <p class="text-gray-400 mt-1">مراقبة دورة الإيرادات وأداء الفروع</p>
        </div>

        <div class="grid grid-cols-2 md:grid-cols-4 gap-3">
          <div class="glass rounded-2xl p-4">
            <div class="text-2xl mb-1">🎯</div>
            <p class="text-xs text-gray-400">إجمالي المستهدف</p>
            <p class="text-2xl font-display font-black mt-1">1.2B <span class="text-xs text-gray-400">ج.م</span></p>
          </div>
          <div class="glass rounded-2xl p-4">
            <div class="text-2xl mb-1">💰</div>
            <p class="text-xs text-gray-400">تم التحصيل</p>
            <p class="text-2xl font-display font-black text-[#38bdf8] mt-1">842M <span class="text-xs text-gray-400">ج.م</span></p>
          </div>
          <div class="glass rounded-2xl p-4">
            <div class="text-2xl mb-1">⚠️</div>
            <p class="text-xs text-gray-400">متأخرات</p>
            <p class="text-2xl font-display font-black text-destructive mt-1">358M <span class="text-xs text-gray-400">ج.م</span></p>
          </div>
          <div class="glass rounded-2xl p-4">
            <div class="text-2xl mb-1">📈</div>
            <p class="text-xs text-gray-400">كفاءة التحصيل</p>
            <p class="text-2xl font-display font-black text-green-400 mt-1">70.1%</p>
          </div>
        </div>

        <div class="glass rounded-3xl p-6">
          <h2 class="font-display font-bold text-xl mb-6">حالة التحصيل حسب المنطقة</h2>
          <div class="space-y-6" id="regionsContainer">
            <!-- Rendered by JS -->
          </div>
        </div>
      </div>
"""

admin_messages_html = """
      <div class="space-y-6 max-w-7xl mx-auto w-full">
        <div>
          <h1 class="text-3xl md:text-4xl font-display font-black flex items-center gap-3">
            <i class="fa-solid fa-envelope text-[#38bdf8]"></i> مركز الرسائل والتحفيز
          </h1>
          <p class="text-gray-400 mt-1">إرسال تنبيهات جماعية ورسائل مخصصة حسب السلوك</p>
        </div>

        <div class="grid lg:grid-cols-2 gap-6">
          
          <div class="glass rounded-3xl p-6">
            <h2 class="font-display font-bold text-xl mb-6 flex items-center gap-2">
              <i class="fa-solid fa-pen-to-square text-[#38bdf8]"></i> رسالة جديدة
            </h2>
            
            <div class="space-y-4">
              <div>
                <label class="block text-sm font-bold text-gray-400 mb-2">الجمهور المستهدف</label>
                <div class="grid grid-cols-2 gap-2">
                  <button class="px-4 py-3 rounded-xl border border-amber-400 text-amber-400 bg-amber-400/10 font-bold transition">الجميع (تنبيه عام)</button>
                  <button class="px-4 py-3 rounded-xl border border-border bg-[oklch(0.2_0.02_250)] text-gray-300 font-bold transition hover:bg-[oklch(0.25_0.02_250)]">فئة الاستهلاك العالي</button>
                  <button class="px-4 py-3 rounded-xl border border-border bg-[oklch(0.2_0.02_250)] text-gray-300 font-bold transition hover:bg-[oklch(0.25_0.02_250)]">المناطق المهددة</button>
                  <button class="px-4 py-3 rounded-xl border border-border bg-[oklch(0.2_0.02_250)] text-gray-300 font-bold transition hover:bg-[oklch(0.25_0.02_250)]">الموفرين (شكر ومكافأة)</button>
                </div>
              </div>
              
              <div>
                <label class="block text-sm font-bold text-gray-400 mb-2">قوالب جاهزة</label>
                <div class="flex gap-2 overflow-x-auto pb-2" id="templatesContainer">
                  <!-- Rendered by JS -->
                </div>
              </div>

              <div>
                <label class="block text-sm font-bold text-gray-400 mb-2">نص الرسالة</label>
                <textarea id="messageBody" rows="4" class="w-full bg-[oklch(0.15_0.02_250)] border border-border rounded-xl p-4 text-white focus:outline-none focus:border-[#38bdf8] transition-colors resize-none" placeholder="اكتب رسالتك هنا..."></textarea>
              </div>

              <button id="sendBtn" class="w-full py-4 rounded-xl bg-gradient-electric text-black font-display font-black text-lg hover:scale-[1.02] transition shadow-glow flex items-center justify-center gap-2">
                <i class="fa-solid fa-paper-plane"></i>
                إرسال الآن
              </button>
            </div>
          </div>

          <div class="space-y-6">
            <div class="glass rounded-3xl p-6 h-full">
              <h2 class="font-display font-bold text-xl mb-6">آخر الحملات</h2>
              <div class="space-y-4" id="campaignsContainer">
                <!-- Rendered by JS -->
              </div>
            </div>
          </div>

        </div>
      </div>
"""

with open('admin_analytics.html', 'w', encoding='utf-8') as f:
    f.write(get_base('التحليلات والمؤشرات — Volt x AI', admin_analytics_html, 'admin_analytics.html'))

with open('admin_billing.html', 'w', encoding='utf-8') as f:
    f.write(get_base('التحصيل والماليات — Volt x AI', admin_billing_html, 'admin_billing.html'))

with open('admin_messages.html', 'w', encoding='utf-8') as f:
    f.write(get_base('التواصل الجماعي — Volt x AI', admin_messages_html, 'admin_messages.html'))

print("Generated analytics, billing, messages")
