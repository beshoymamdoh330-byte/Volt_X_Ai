import os
import re

html_path = 'dashboard.html'
with open(html_path, 'r', encoding='utf-8') as f:
    content = f.read()

# I will replace the "Alerts" section completely
alerts_pattern = re.compile(r'(<!-- Alerts -->\s*).*?(?=<!-- Chart Section -->)', re.DOTALL)
alerts_replacement = r'\1<div id="alertsContainer" class="space-y-4"></div>\n\n      '

content = alerts_pattern.sub(alerts_replacement, content)

# I will update the `<script>` block at the bottom
script_replacement = """  <script src="js/db.js"></script>
  <script src="js/main.js"></script>
  <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
  <script>
    const sidebar = document.getElementById('sidebar');
    const overlay = document.getElementById('sidebarOverlay');
    const awayBtn = document.getElementById('awayBtn');
    const awayText = document.getElementById('awayText');
    let isAway = false;

    function toggleSidebar() {
      sidebar.classList.toggle('translate-x-full');
      overlay.classList.toggle('hidden');
    }

    function toggleAway() {
      isAway = !isAway;
      if (isAway) {
        awayBtn.classList.remove('glass', 'hover:bg-card');
        awayBtn.classList.add('bg-amber-400', 'text-black', 'shadow-[0_0_15px_rgba(251,191,36,0.5)]');
        awayText.innerText = 'وضع السفر مُفعل';
        alert('تم تفعيل وضع السفر! سيتم تقليل استهلاك جميع الأجهزة للحد الأدنى.');
      } else {
        awayBtn.classList.add('glass', 'hover:bg-card');
        awayBtn.classList.remove('bg-amber-400', 'text-black', 'shadow-[0_0_15px_rgba(251,191,36,0.5)]');
        awayText.innerText = 'تفعيل وضع السفر';
      }
    }
    
    function renderAlerts() {
      const container = document.getElementById('alertsContainer');
      const messages = window.db.getMessages();
      container.innerHTML = '';
      
      if(messages.length === 0) {
        // Default alert
        container.innerHTML = `
          <div class="glass rounded-2xl p-5 border-l-4 border-destructive flex items-start gap-4">
            <div class="w-11 h-11 rounded-xl bg-destructive/10 flex items-center justify-center flex-shrink-0 animate-pulse-glow">
              <i class="fa-solid fa-wand-magic-sparkles text-xl text-destructive"></i>
            </div>
            <div class="flex-1">
              <h4 class="font-bold mb-1 text-destructive">المحقق الذكي: استهلاك غير طبيعي</h4>
              <p class="text-sm text-gray-400">اكتشف الذكاء الاصطناعي أن <strong>تكييف الصالة</strong> يستهلك طاقة أعلى بـ 40% من المعتاد.</p>
            </div>
          </div>
        `;
        return;
      }
      
      messages.forEach(m => {
        let borderClass = 'border-amber-400';
        let iconColor = 'text-amber-400';
        let bgIcon = 'bg-amber-400/20';
        let iconClass = 'fa-bell';
        
        if(m.type === 'info') {
          borderClass = 'border-[#38bdf8]';
          iconColor = 'text-[#38bdf8]';
          bgIcon = 'bg-[#38bdf8]/20';
          iconClass = 'fa-info-circle';
        }
        
        container.innerHTML += `
          <div class="glass rounded-2xl p-5 border-r-4 ${borderClass} flex items-start gap-4 animate-fade-in">
            <div class="w-11 h-11 rounded-xl ${bgIcon} flex items-center justify-center flex-shrink-0">
              <i class="fa-solid ${iconClass} text-xl ${iconColor}"></i>
            </div>
            <div class="flex-1">
              <h4 class="font-bold mb-1">${m.title}</h4>
              <p class="text-sm text-gray-400">${m.body}</p>
            </div>
          </div>
        `;
      });
    }

    document.addEventListener('DOMContentLoaded', () => {
      renderAlerts();
      
      // Chart setup
      if(typeof Chart !== 'undefined') {
        const ctx = document.getElementById('usageChart').getContext('2d');
        new Chart(ctx, {
          type: 'line',
          data: {
            labels: ['12 ص', '4 ص', '8 ص', '12 م', '4 م', '8 م', '11 م'],
            datasets: [{
              label: 'الاستهلاك (kWh)',
              data: [1.2, 0.8, 2.1, 3.5, 4.2, 5.8, 3.1],
              borderColor: '#38bdf8',
              backgroundColor: 'rgba(56, 189, 248, 0.1)',
              borderWidth: 3,
              fill: true,
              tension: 0.4,
              pointBackgroundColor: '#0f172a',
              pointBorderColor: '#38bdf8',
              pointBorderWidth: 2,
              pointRadius: 4,
              pointHoverRadius: 6
            }]
          },
          options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
              legend: { display: false },
              tooltip: {
                backgroundColor: 'rgba(15, 23, 42, 0.9)',
                titleFont: { family: 'Tajawal', size: 14 },
                bodyFont: { family: 'Tajawal', size: 14 },
                padding: 12,
                borderColor: 'rgba(56, 189, 248, 0.3)',
                borderWidth: 1,
                displayColors: false,
              }
            },
            scales: {
              y: {
                beginAtZero: true,
                grid: { color: 'rgba(255, 255, 255, 0.05)', drawBorder: false },
                ticks: { color: '#94a3b8', font: { family: 'Tajawal' } }
              },
              x: {
                grid: { display: false, drawBorder: false },
                ticks: { color: '#94a3b8', font: { family: 'Tajawal' } }
              }
            },
            interaction: {
              intersect: false,
              mode: 'index',
            },
          }
        });
      }
    });
  </script>
</body>"""

# Remove old scripts completely
content = re.sub(r'<script src="js/db\.js"></script>\n\s*', '', content)
content = re.sub(r'<script src="js/main\.js"></script>\s*<script src="https://cdn.jsdelivr.net/npm/chart\.js"></script>\s*<script>.*?</script>\s*</body>', script_replacement, content, flags=re.DOTALL)

with open(html_path, 'w', encoding='utf-8') as f:
    f.write(content)
print("dashboard updated")
