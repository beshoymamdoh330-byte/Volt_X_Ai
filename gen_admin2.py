import os
from gen_admin import get_base

admin_forecast_html = """
      <div class="space-y-6 max-w-7xl mx-auto w-full">
        <div>
          <h1 class="text-3xl md:text-4xl font-display font-black flex items-center gap-3">
            <i class="fa-solid fa-bolt text-green-400"></i> التنبؤ بالأحمال (7 أيام)
          </h1>
          <p class="text-gray-400 mt-1">توقعات مدعومة بالذكاء الاصطناعي لإدارة القدرات وتفادي الانقطاعات</p>
        </div>

        <div class="grid grid-cols-2 md:grid-cols-4 gap-3" id="forecastCards">
          <!-- Rendered by JS -->
        </div>

        <div class="glass rounded-3xl p-6">
          <div class="flex flex-wrap items-center justify-between mb-6 gap-4">
            <div>
              <h2 class="font-display font-bold text-xl flex items-center gap-2" id="chartTitle">
                التوقع اليوم
              </h2>
              <p class="text-sm text-gray-400 mt-1">توزيع الأحمال على مدار الساعة</p>
            </div>
            
            <div class="flex items-center gap-3">
              <div class="flex items-center gap-2 text-sm text-gray-400">
                <span class="w-3 h-3 rounded-full bg-amber-400 shadow-[0_0_10px_rgba(251,191,36,0.5)]"></span>
                الحمل المتوقع
              </div>
            </div>
          </div>

          <!-- Chart Area -->
          <div class="relative w-full h-[350px] bg-[oklch(0.15_0.02_250)] rounded-2xl border border-border p-4 overflow-hidden">
            
            <!-- Safe Zone background -->
            <div class="absolute bottom-0 left-0 w-full h-[60%] bg-gradient-to-t from-green-500/10 to-transparent pointer-events-none"></div>
            <!-- Danger Zone background -->
            <div class="absolute top-0 left-0 w-full h-[40%] bg-gradient-to-b from-destructive/10 to-transparent pointer-events-none border-b border-destructive/20 dashed">
              <span class="absolute top-2 right-2 text-xs font-bold text-destructive/50">منطقة ذروة عالية</span>
            </div>

            <div class="absolute inset-0 p-4 pt-8 pb-10 flex items-end gap-1" id="chartContainer">
              <!-- Rendered by JS -->
            </div>
            
            <div class="absolute bottom-2 left-0 w-full flex justify-between px-6 text-xs text-gray-500 font-bold" id="timeLabels">
              <span>12 ص</span>
              <span>4 ص</span>
              <span>8 ص</span>
              <span>12 م</span>
              <span>4 م</span>
              <span>8 م</span>
              <span>11 م</span>
            </div>
          </div>
        </div>
      </div>
"""

admin_fraud_html = """
      <div class="space-y-6 max-w-7xl mx-auto w-full">
        <div>
          <h1 class="text-3xl md:text-4xl font-display font-black flex items-center gap-3">
            <i class="fa-solid fa-shield-halved text-destructive"></i> كشف التلاعب والاحتيال
          </h1>
          <p class="text-gray-400 mt-1">نموذج AI يكتشف الأنماط الشاذة في الاستهلاك تلقائياً</p>
        </div>

        <div class="grid grid-cols-2 md:grid-cols-4 gap-3">
          <div class="glass rounded-2xl p-4 animate-fade-in" style="animation-delay: 0s;">
            <div class="text-2xl mb-1">🚨</div>
            <p class="text-xs text-gray-400">حالات هذا الشهر</p>
            <p class="text-2xl font-display font-black text-destructive mt-1">312</p>
          </div>
          <div class="glass rounded-2xl p-4 animate-fade-in" style="animation-delay: 0.05s;">
            <div class="text-2xl mb-1">💸</div>
            <p class="text-xs text-gray-400">خسائر مقدّرة</p>
            <p class="text-2xl font-display font-black text-amber-400 mt-1">8.4M <span class="text-xs">ج.م</span></p>
          </div>
          <div class="glass rounded-2xl p-4 animate-fade-in" style="animation-delay: 0.1s;">
            <div class="text-2xl mb-1">✅</div>
            <p class="text-xs text-gray-400">تم الاسترداد</p>
            <p class="text-2xl font-display font-black text-green-400 mt-1">5.1M <span class="text-xs">ج.م</span></p>
          </div>
          <div class="glass rounded-2xl p-4 animate-fade-in" style="animation-delay: 0.15s;">
            <div class="text-2xl mb-1">🧠</div>
            <p class="text-xs text-gray-400">دقة النموذج</p>
            <p class="text-2xl font-display font-black text-[#38bdf8] mt-1">89%</p>
          </div>
        </div>

        <div class="flex gap-2">
          <button class="px-4 py-2 rounded-xl text-sm font-bold transition flex items-center gap-2 bg-destructive text-white filter-btn" data-filter="all">
            كل الحالات <span class="px-1.5 py-0.5 rounded bg-black/30 text-xs count-all">5</span>
          </button>
          <button class="px-4 py-2 rounded-xl text-sm font-bold transition flex items-center gap-2 bg-[oklch(0.2_0.02_250)] hover:bg-[oklch(0.25_0.02_250)] text-gray-300 filter-btn" data-filter="critical">
            حرجة <span class="px-1.5 py-0.5 rounded bg-black/30 text-xs count-critical">1</span>
          </button>
          <button class="px-4 py-2 rounded-xl text-sm font-bold transition flex items-center gap-2 bg-[oklch(0.2_0.02_250)] hover:bg-[oklch(0.25_0.02_250)] text-gray-300 filter-btn" data-filter="high">
            عالية <span class="px-1.5 py-0.5 rounded bg-black/30 text-xs count-high">2</span>
          </button>
        </div>

        <div class="space-y-3" id="casesContainer">
          <!-- Rendered by JS -->
        </div>

        <div class="glass rounded-3xl p-6">
          <h3 class="font-display font-bold text-xl mb-4">أنماط التلاعب</h3>
          <div class="grid md:grid-cols-3 gap-4">
            <div class="p-4 rounded-2xl border bg-destructive/10 border-destructive/30">
              <p class="text-xs text-gray-400">نمط شائع</p>
              <h4 class="font-display font-bold mt-1 text-destructive">تلاعب في العداد</h4>
              <p class="text-3xl font-display font-black mt-2">
                84 <span class="text-sm text-gray-400">حالة</span>
              </p>
            </div>
            <div class="p-4 rounded-2xl border bg-amber-400/10 border-amber-400/30">
              <p class="text-xs text-gray-400">نمط صاعد</p>
              <h4 class="font-display font-bold mt-1 text-amber-400">استهلاك ليلي غير مبرر</h4>
              <p class="text-3xl font-display font-black mt-2">
                42 <span class="text-sm text-gray-400">حالة</span>
              </p>
            </div>
            <div class="p-4 rounded-2xl border bg-[#38bdf8]/10 border-[#38bdf8]/30">
              <p class="text-xs text-gray-400">نمط مكتشف حديثاً</p>
              <h4 class="font-display font-bold mt-1 text-[#38bdf8]">هبوط مفاجئ في الصيف</h4>
              <p class="text-3xl font-display font-black mt-2">
                18 <span class="text-sm text-gray-400">حالة</span>
              </p>
            </div>
          </div>
        </div>
      </div>
      
      <script>
      // The rest of the JS will be handled separately if needed, but for now we only fix HTML text.
      // We'll append the JS back.
      </script>
"""

admin_medical_html = """
      <div class="space-y-6 max-w-5xl mx-auto w-full">
        <div>
          <h1 class="text-3xl md:text-4xl font-display font-black flex items-center gap-3">
            <i class="fa-solid fa-file-medical text-[#38bdf8]"></i> سجل الاستثناءات الطبية
          </h1>
          <p class="text-gray-400 mt-1">مراجعة واعتماد طلبات المرضى لأجهزة دعم الحياة لتجنب قطع التيار</p>
        </div>

        <div class="grid grid-cols-2 md:grid-cols-4 gap-3">
          <div class="glass rounded-2xl p-4">
            <div class="text-2xl mb-1">⏳</div>
            <p class="text-xs text-gray-400">الطلبات المعلقة</p>
            <p class="text-2xl font-display font-black text-amber-400 mt-1">12</p>
          </div>
          <div class="glass rounded-2xl p-4">
            <div class="text-2xl mb-1">✅</div>
            <p class="text-xs text-gray-400">تم الموافقة</p>
            <p class="text-2xl font-display font-black text-green-400 mt-1">843</p>
          </div>
          <div class="glass rounded-2xl p-4">
            <div class="text-2xl mb-1">❌</div>
            <p class="text-xs text-gray-400">مرفوض</p>
            <p class="text-2xl font-display font-black text-destructive mt-1">21</p>
          </div>
          <div class="glass rounded-2xl p-4">
            <div class="text-2xl mb-1">🏥</div>
            <p class="text-xs text-gray-400">تأمين الحالات</p>
            <p class="text-2xl font-display font-black text-[#38bdf8] mt-1">100%</p>
          </div>
        </div>

        <div class="glass rounded-3xl p-6">
          <div class="flex flex-wrap items-center justify-between mb-6 gap-4">
            <h2 class="font-display font-bold text-xl">سجل الحالات</h2>
            <div class="flex gap-2">
              <button class="px-4 py-2 rounded-xl text-sm font-bold transition bg-[#38bdf8] text-black filter-btn" data-status="all">الكل</button>
              <button class="px-4 py-2 rounded-xl text-sm font-bold transition glass hover:bg-card filter-btn" data-status="pending">قيد المراجعة</button>
              <button class="px-4 py-2 rounded-xl text-sm font-bold transition glass hover:bg-card filter-btn" data-status="approved">موافق عليه</button>
              <button class="px-4 py-2 rounded-xl text-sm font-bold transition glass hover:bg-card filter-btn" data-status="rejected">مرفوض</button>
            </div>
          </div>
          
          <div class="overflow-x-auto">
            <table class="w-full text-sm text-right">
              <thead class="text-xs text-gray-400 uppercase bg-black/20">
                <tr>
                  <th class="px-4 py-3 rounded-r-xl">المريض</th>
                  <th class="px-4 py-3">الجهاز</th>
                  <th class="px-4 py-3">المرفقات</th>
                  <th class="px-4 py-3">تاريخ الطلب</th>
                  <th class="px-4 py-3">الحالة</th>
                  <th class="px-4 py-3 rounded-l-xl text-center">إجراء</th>
                </tr>
              </thead>
              <tbody id="tableBody">
                <!-- Rendered by JS -->
              </tbody>
            </table>
          </div>
        </div>
      </div>
"""

with open('admin_forecast.html', 'w', encoding='utf-8') as f:
    f.write(get_base('التنبؤ بالأحمال — Volt x AI', admin_forecast_html, 'admin_forecast.html'))

with open('admin_fraud.html', 'w', encoding='utf-8') as f:
    f.write(get_base('بلاغات التلاعب — Volt x AI', admin_fraud_html, 'admin_fraud.html'))

with open('admin_medical.html', 'w', encoding='utf-8') as f:
    f.write(get_base('الحالات الطبية — Volt x AI', admin_medical_html, 'admin_medical.html'))

print("Generated forecast, fraud, medical")
