import os

js_fraud = """
<script>
  const cases = [
    { id: "FRD-992", user: "محطة وقود النور", type: "تلاعب في العداد", risk: "critical", location: "المنطقة الصناعية، 6 أكتوبر", estimatedLoss: "450,000", probability: 98, status: "pending" },
    { id: "FRD-991", user: "مخبز آلي", type: "استهلاك ليلي غير مبرر", risk: "high", location: "وسط البلد، القاهرة", estimatedLoss: "120,000", probability: 92, status: "pending" },
    { id: "FRD-988", user: "فيلا سكنية", type: "تجاوز السعة المتعاقد عليها", risk: "high", location: "التجمع الخامس", estimatedLoss: "85,000", probability: 85, status: "pending" },
    { id: "FRD-985", user: "مغسلة سيارات", type: "تلاعب في العداد", risk: "medium", location: "مدينة نصر", estimatedLoss: "40,000", probability: 76, status: "resolved" },
    { id: "FRD-982", user: "ورشة خراطة", type: "هبوط مفاجئ في الصيف", risk: "critical", location: "شبرا الخيمة", estimatedLoss: "210,000", probability: 95, status: "resolved" }
  ];

  const container = document.getElementById('casesContainer');
  if(container) {
    const renderCases = (filter = 'all') => {
      container.innerHTML = '';
      const filtered = filter === 'all' ? cases : cases.filter(c => c.risk === filter);
      filtered.forEach(c => {
        const riskColor = c.risk === 'critical' ? 'text-destructive bg-destructive/10 border-destructive/30' : 
                          c.risk === 'high' ? 'text-amber-400 bg-amber-400/10 border-amber-400/30' : 
                          'text-[#38bdf8] bg-[#38bdf8]/10 border-[#38bdf8]/30';
        container.innerHTML += `
          <div class="p-4 rounded-2xl glass flex flex-col md:flex-row gap-4 items-start md:items-center justify-between border-l-4 ${c.risk === 'critical' ? 'border-destructive' : c.risk === 'high' ? 'border-amber-400' : 'border-[#38bdf8]'} transition hover:bg-white/5 cursor-pointer">
            <div class="flex-1">
              <div class="flex items-center gap-2 mb-1">
                <span class="font-display font-bold text-lg">${c.user}</span>
                <span class="px-2 py-0.5 rounded text-[10px] font-bold ${riskColor} border">${c.id}</span>
                ${c.status === 'resolved' ? '<span class="px-2 py-0.5 rounded text-[10px] font-bold text-green-400 bg-green-400/10 border border-green-400/30">تم الحل</span>' : ''}
              </div>
              <p class="text-sm text-gray-400 flex items-center gap-2">
                <i class="fa-solid fa-location-dot"></i> ${c.location}
              </p>
            </div>
            <div class="flex items-center gap-6 w-full md:w-auto">
              <div>
                <p class="text-xs text-gray-400">النمط المكتشف</p>
                <p class="font-bold text-sm text-white">${c.type}</p>
              </div>
              <div>
                <p class="text-xs text-gray-400">الخسارة المقدرة</p>
                <p class="font-bold text-sm text-destructive">${c.estimatedLoss} ج.م</p>
              </div>
              <div class="text-center">
                <div class="w-12 h-12 rounded-full flex items-center justify-center font-bold border-2 ${c.probability > 95 ? 'border-destructive text-destructive' : 'border-amber-400 text-amber-400'}">
                  ${c.probability}%
                </div>
                <p class="text-[10px] text-gray-400 mt-1">احتمالية</p>
              </div>
              <button class="px-4 py-2 rounded-xl bg-gradient-electric text-black font-bold text-sm hover:scale-105 transition shadow-glow whitespace-nowrap">
                مراجعة
              </button>
            </div>
          </div>
        `;
      });
    };
    renderCases();
    
    document.querySelectorAll('.filter-btn').forEach(btn => {
      btn.addEventListener('click', (e) => {
        document.querySelectorAll('.filter-btn').forEach(b => {
          b.classList.remove('bg-destructive', 'text-white');
          b.classList.add('bg-[oklch(0.2_0.02_250)]', 'text-gray-300');
        });
        e.currentTarget.classList.add('bg-destructive', 'text-white');
        e.currentTarget.classList.remove('bg-[oklch(0.2_0.02_250)]', 'text-gray-300');
        renderCases(e.currentTarget.dataset.filter);
      });
    });
  }
</script>
"""

js_medical = """
<script>
  const requests = [
    { id: "MED-092", patient: "محمد السيد", device: "جهاز تنفس صناعي", location: "المعادي", date: "2023-11-20", status: "pending", attachment: "تقرير_طبي.pdf" },
    { id: "MED-091", patient: "فاطمة أحمد", device: "مكثف أكسجين", location: "مدينة نصر", date: "2023-11-19", status: "approved", attachment: "روشتة.pdf" },
    { id: "MED-088", patient: "محمود حسن", device: "جهاز غسيل كلوي", location: "الزمالك", date: "2023-11-18", status: "approved", attachment: "شهادة_مستشفى.pdf" },
    { id: "MED-085", patient: "سعاد علي", device: "سرير طبي كهربائي", location: "الدقي", date: "2023-11-15", status: "rejected", attachment: "طلب_غير_مكتمل.pdf" }
  ];

  const tbody = document.getElementById('tableBody');
  if(tbody) {
    const renderTable = (filter = 'all') => {
      tbody.innerHTML = '';
      const filtered = filter === 'all' ? requests : requests.filter(r => r.status === filter);
      filtered.forEach(r => {
        const statusClass = r.status === 'pending' ? 'text-amber-400 bg-amber-400/10' : 
                            r.status === 'approved' ? 'text-green-400 bg-green-400/10' : 
                            'text-destructive bg-destructive/10';
        const statusText = r.status === 'pending' ? 'قيد المراجعة' : 
                           r.status === 'approved' ? 'موافق عليه' : 'مرفوض';
        tbody.innerHTML += `
          <tr class="border-b border-border/50 hover:bg-white/5 transition">
            <td class="px-4 py-3 font-bold">${r.patient}<br><span class="text-xs text-gray-400 font-normal">${r.location}</span></td>
            <td class="px-4 py-3 text-sm text-gray-300">${r.device}</td>
            <td class="px-4 py-3">
              <a href="#" class="text-[#38bdf8] hover:underline text-xs flex items-center gap-1 justify-end">
                <i class="fa-solid fa-paperclip"></i> ${r.attachment}
              </a>
            </td>
            <td class="px-4 py-3 text-sm text-gray-400">${r.date}</td>
            <td class="px-4 py-3">
              <span class="px-2 py-1 rounded text-xs font-bold ${statusClass}">${statusText}</span>
            </td>
            <td class="px-4 py-3 text-center">
              ${r.status === 'pending' ? `
                <div class="flex items-center justify-center gap-2">
                  <button class="w-8 h-8 rounded bg-green-400/10 text-green-400 hover:bg-green-400 hover:text-black transition" title="اعتماد">
                    <i class="fa-solid fa-check"></i>
                  </button>
                  <button class="w-8 h-8 rounded bg-destructive/10 text-destructive hover:bg-destructive hover:text-black transition" title="رفض">
                    <i class="fa-solid fa-xmark"></i>
                  </button>
                </div>
              ` : `
                <button class="text-gray-400 hover:text-white transition text-xs underline">عرض التفاصيل</button>
              `}
            </td>
          </tr>
        `;
      });
    };
    renderTable();
    
    document.querySelectorAll('.filter-btn').forEach(btn => {
      btn.addEventListener('click', (e) => {
        document.querySelectorAll('.filter-btn').forEach(b => {
          b.classList.remove('bg-[#38bdf8]', 'text-black');
          b.classList.add('glass', 'text-white');
        });
        e.currentTarget.classList.add('bg-[#38bdf8]', 'text-black');
        e.currentTarget.classList.remove('glass', 'text-white');
        renderTable(e.currentTarget.dataset.status);
      });
    });
  }
</script>
"""

js_forecast = """
<script>
  const forecastData = [
    { day: "اليوم", load: "21.8", risk: "high", riskLabel: "85%", capacity: "26.0", state: "حرج" },
    { day: "غداً", load: "19.5", risk: "medium", riskLabel: "45%", capacity: "26.0", state: "مستقر" },
    { day: "الخميس", load: "18.2", risk: "low", riskLabel: "20%", capacity: "26.0", state: "آمن" },
    { day: "الجمعة", load: "16.5", risk: "low", riskLabel: "10%", capacity: "26.0", state: "آمن" },
    { day: "السبت", load: "17.8", risk: "low", riskLabel: "15%", capacity: "26.0", state: "آمن" }
  ];

  const cardsContainer = document.getElementById('forecastCards');
  if(cardsContainer) {
    forecastData.forEach((d, i) => {
      const isToday = i === 0;
      const riskColor = d.risk === 'high' ? 'text-destructive' : d.risk === 'medium' ? 'text-amber-400' : 'text-green-400';
      const bgRisk = d.risk === 'high' ? 'bg-destructive/10 border-destructive/30' : 
                     d.risk === 'medium' ? 'bg-amber-400/10 border-amber-400/30' : 
                     'bg-green-400/10 border-green-400/30';
      
      cardsContainer.innerHTML += `
        <div class="glass rounded-2xl p-4 animate-fade-in border ${isToday ? 'border-amber-400/50 shadow-[0_0_15px_rgba(251,191,36,0.15)]' : 'border-border/50'} cursor-pointer hover:bg-white/5 transition" onclick="document.getElementById('chartTitle').innerText='التوقع ${d.day}'">
          <div class="flex items-center justify-between mb-3">
            <span class="font-bold ${isToday ? 'text-amber-400' : 'text-gray-300'}">${d.day}</span>
            <span class="px-2 py-0.5 rounded text-[10px] font-bold ${riskColor} ${bgRisk} border">${d.state}</span>
          </div>
          <div class="flex items-baseline gap-1 mb-2">
            <span class="text-2xl font-display font-black">${d.load}</span>
            <span class="text-xs text-gray-400">GW</span>
          </div>
          <div class="w-full bg-black/40 rounded-full h-1.5 mb-1">
            <div class="h-1.5 rounded-full ${d.risk === 'high' ? 'bg-destructive w-[85%]' : d.risk === 'medium' ? 'bg-amber-400 w-[60%]' : 'bg-green-400 w-[40%]'}"></div>
          </div>
          <p class="text-[10px] text-gray-400 text-left">مخاطرة ${d.riskLabel}</p>
        </div>
      `;
    });
  }

  const chartContainer = document.getElementById('chartContainer');
  if(chartContainer) {
    const hours = 24;
    for(let i=0; i<hours; i++) {
      let val = 40 + Math.random() * 20;
      if(i > 18 && i < 22) val = 85 + Math.random() * 10;
      const isHigh = val > 80;
      chartContainer.innerHTML += `
        <div class="flex-1 flex flex-col justify-end group h-full relative">
          <div class="w-full rounded-t-sm transition-all duration-500 hover:opacity-80 ${isHigh ? 'bg-gradient-to-t from-destructive/80 to-destructive' : 'bg-gradient-to-t from-amber-400/80 to-amber-400'}" style="height: ${val}%"></div>
          <div class="opacity-0 group-hover:opacity-100 absolute -top-8 left-1/2 -translate-x-1/2 bg-black text-white text-xs px-2 py-1 rounded shadow-lg pointer-events-none transition-opacity whitespace-nowrap z-10">
            ${(val/100*26).toFixed(1)} GW
          </div>
        </div>
      `;
    }
  }
</script>
"""

js_billing = """
<script>
  const regions = [
    { name: "القاهرة الكبرى", target: 450, collected: 380, color: "text-[#38bdf8]", bg: "bg-[#38bdf8]" },
    { name: "الإسكندرية", target: 280, collected: 210, color: "text-amber-400", bg: "bg-amber-400" },
    { name: "الدلتا", target: 310, collected: 190, color: "text-destructive", bg: "bg-destructive" },
    { name: "الصعيد", target: 160, collected: 62, color: "text-destructive", bg: "bg-destructive" }
  ];

  const rc = document.getElementById('regionsContainer');
  if(rc) {
    regions.forEach(r => {
      const pct = Math.round((r.collected / r.target) * 100);
      rc.innerHTML += `
        <div>
          <div class="flex items-center justify-between mb-2">
            <h3 class="font-bold text-gray-300">${r.name}</h3>
            <span class="text-sm font-bold ${r.color}">${pct}%</span>
          </div>
          <div class="w-full h-3 rounded-full bg-[oklch(0.2_0.02_250)] overflow-hidden mb-2">
            <div class="h-full rounded-full ${r.bg} shadow-glow" style="width: ${pct}%"></div>
          </div>
          <div class="flex items-center justify-between text-xs text-gray-400">
            <span>مستهدف: ${r.target}M</span>
            <span>محصل: ${r.collected}M</span>
          </div>
        </div>
      `;
    });
  }
</script>
"""

js_messages = """
<script>
  const templates = [
    { id: 1, title: "تحذير ذروة", text: "عزيزي المشترك، نقترب من وقت الذروة (7م - 9م). نرجو ترشيد الاستهلاك لتجنب زيادة الأحمال." },
    { id: 2, title: "شكر وتقدير", text: "شكراً لالتزامك بترشيد الاستهلاك خلال وقت الذروة! تم إضافة 50 نقطة مكافأة لرصيدك." },
    { id: 3, title: "تنبيه فاتورة", text: "تم إصدار فاتورة الشهر الحالي. يمكنك سدادها الآن عبر التطبيق لتجنب الغرامات." }
  ];

  const tc = document.getElementById('templatesContainer');
  const textarea = document.getElementById('messageBody');
  
  if(tc && textarea) {
    templates.forEach(t => {
      const btn = document.createElement('button');
      btn.className = "px-4 py-2 rounded-xl bg-[oklch(0.2_0.02_250)] text-gray-300 text-sm whitespace-nowrap hover:bg-[#38bdf8]/20 hover:text-[#38bdf8] transition";
      btn.innerText = t.title;
      btn.onclick = () => { textarea.value = t.text; };
      tc.appendChild(btn);
    });
  }

  const campaigns = [
    { target: "الجميع", sentAt: "اليوم، 10:00 ص", status: "تم الإرسال (98%)" },
    { target: "الاستهلاك العالي", sentAt: "أمس، 7:30 م", status: "تم الإرسال (95%)" }
  ];

  const cc = document.getElementById('campaignsContainer');
  if(cc) {
    campaigns.forEach(c => {
      cc.innerHTML += `
        <div class="p-4 rounded-xl glass border-l-2 border-[#38bdf8]">
          <div class="flex items-center justify-between mb-1">
            <p class="font-bold text-sm text-gray-300">إلى: ${c.target}</p>
            <span class="text-xs text-green-400 bg-green-400/10 px-2 py-0.5 rounded">${c.status}</span>
          </div>
          <p class="text-xs text-gray-500"><i class="fa-regular fa-clock"></i> ${c.sentAt}</p>
        </div>
      `;
    });
  }

  const btn = document.getElementById('sendBtn');
  if(btn) {
    btn.onclick = () => {
      if(!textarea.value.trim()) return;
      btn.innerHTML = `<i class="fa-solid fa-check"></i> تم الإرسال`;
      btn.classList.replace('bg-gradient-electric', 'bg-green-400');
      btn.classList.add('text-black');
      setTimeout(() => {
        btn.innerHTML = `<i class="fa-solid fa-paper-plane"></i> إرسال الآن`;
        btn.classList.replace('bg-green-400', 'bg-gradient-electric');
        textarea.value = '';
      }, 2000);
    };
  }
</script>
"""

js_analytics = """
<script>
  setTimeout(() => {
    if(typeof Chart !== 'undefined') {
      const loadCtx = document.getElementById('loadChart').getContext('2d');
      new Chart(loadCtx, {
        type: 'line',
        data: {
          labels: ['12am', '4am', '8am', '12pm', '4pm', '8pm', '11pm'],
          datasets: [
            {
              label: 'اليوم',
              data: [12, 11, 15, 18, 19, 21.8, 16],
              borderColor: '#facc15',
              backgroundColor: 'rgba(250, 204, 21, 0.1)',
              borderWidth: 3,
              fill: true,
              tension: 0.4
            },
            {
              label: 'الأمس',
              data: [11.5, 10.8, 14, 17.5, 18.2, 20.5, 15.5],
              borderColor: 'oklch(0.4 0.05 250)',
              borderWidth: 2,
              borderDash: [5, 5],
              tension: 0.4
            }
          ]
        },
        options: {
          responsive: true,
          maintainAspectRatio: false,
          plugins: { legend: { display: false } },
          scales: {
            y: { grid: { color: 'rgba(255,255,255,0.05)' }, border: { display: false } },
            x: { grid: { display: false }, border: { display: false } }
          }
        }
      });

      const catCtx = document.getElementById('categoryChart').getContext('2d');
      new Chart(catCtx, {
        type: 'doughnut',
        data: {
          labels: ['المنازل', 'التجاري', 'الصناعي'],
          datasets: [{
            data: [45, 25, 30],
            backgroundColor: ['#38bdf8', '#facc15', 'oklch(0.7 0.22 25)'],
            borderWidth: 0,
            hoverOffset: 4
          }]
        },
        options: {
          responsive: true,
          maintainAspectRatio: false,
          plugins: {
            legend: { position: 'bottom', labels: { color: '#9ca3af', padding: 20 } }
          },
          cutout: '75%'
        }
      });
    }
  }, 100);
</script>
"""

# Append scripts to their respective files
files_js = {
    'admin_fraud.html': js_fraud,
    'admin_medical.html': js_medical,
    'admin_forecast.html': js_forecast,
    'admin_billing.html': js_billing,
    'admin_messages.html': js_messages,
    'admin_analytics.html': js_analytics
}

for file, script in files_js.items():
    if os.path.exists(file):
        with open(file, 'a', encoding='utf-8') as f:
            f.write(script)
        print(f"Injected JS into {file}")
