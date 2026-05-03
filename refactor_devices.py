import os
import re

html_path = 'dashboard_devices.html'
with open(html_path, 'r', encoding='utf-8') as f:
    content = f.read()

content = re.sub(r'(<div id="gridView"[^>]*>).*?(?=</div>\s*<!-- Map View -->)', r'\1\n', content, flags=re.DOTALL)
content = re.sub(r'(<div id="mapView"[^>]*>).*?(?=</div>\s*<!-- Add Device Modal -->)', r'\1\n', content, flags=re.DOTALL)

script_replacement = """  <script src="js/db.js"></script>
  <script src="js/main.js"></script>
  <script>
    // --- View Toggle ---
    const gridView = document.getElementById('gridView');
    const mapView = document.getElementById('mapView');
    const viewGridBtn = document.getElementById('viewGridBtn');
    const viewMapBtn = document.getElementById('viewMapBtn');

    function setView(view) {
      if(view === 'grid') {
        gridView.classList.remove('hidden');
        mapView.classList.add('hidden');
        viewGridBtn.classList.replace('text-gray-400', 'bg-card');
        viewGridBtn.classList.add('shadow-sm');
        viewMapBtn.classList.replace('bg-card', 'text-gray-400');
        viewMapBtn.classList.remove('shadow-sm');
      } else {
        gridView.classList.add('hidden');
        mapView.classList.remove('hidden');
        viewMapBtn.classList.replace('text-gray-400', 'bg-card');
        viewMapBtn.classList.add('shadow-sm');
        viewGridBtn.classList.replace('bg-card', 'text-gray-400');
        viewGridBtn.classList.remove('shadow-sm');
      }
    }

    // --- DB Logic ---
    function renderDevices() {
      const devices = window.db.getDevices();
      gridView.innerHTML = '';
      mapView.innerHTML = '';
      
      if(devices.length === 0) {
        gridView.innerHTML = '<p class="col-span-full text-center text-gray-400 py-10">لا توجد أجهزة مضافة.</p>';
        return;
      }

      devices.forEach(d => {
        const bgOpacity = d.isOn ? 'opacity-100' : 'opacity-0';
        const powerClass = d.isOn ? 'text-amber-400 text-neon-yellow' : 'text-gray-400';
        const knobClass = d.isOn ? '-translate-x-[24px]' : 'translate-x-0';
        const iconBg = d.isOn ? 'bg-[#38bdf8] text-black shadow-glow' : 'bg-[oklch(0.2_0.02_250)] text-gray-400';
        const toggleBg = d.isOn ? 'bg-[#38bdf8]' : 'bg-[oklch(0.2_0.02_250)]';
        const borderClass = d.isOn ? 'electric-border' : 'border border-border/50';

        gridView.innerHTML += `
          <div class="device-card relative p-6 rounded-3xl transition-all duration-300 overflow-hidden cursor-pointer glass ${borderClass}" onclick="toggleDeviceDB('${d.id}')">
            <div class="absolute inset-0 bg-gradient-to-br from-[#38bdf8]/10 to-transparent pointer-events-none device-bg transition-opacity ${bgOpacity}"></div>
            
            <div class="relative flex justify-between items-start mb-6">
              <div class="device-icon-box p-3 rounded-2xl transition-colors ${iconBg}">
                <i class="fa-solid ${d.icon} text-2xl"></i>
              </div>
              <div class="device-toggle w-12 h-6 rounded-full transition-colors flex items-center px-1 ${toggleBg}">
                <div class="device-knob w-4 h-4 rounded-full bg-white shadow-sm transition-transform duration-300 ${knobClass}"></div>
              </div>
            </div>

            <div class="relative">
              <div class="flex justify-between items-start">
                <div>
                  <h3 class="font-bold text-lg mb-1">${d.name}</h3>
                  <p class="text-sm text-gray-400 mb-4">${d.room}</p>
                </div>
                <button onclick="event.stopPropagation(); deleteDeviceDB('${d.id}')" class="text-xs text-destructive hover:underline p-1"><i class="fa-solid fa-trash"></i></button>
              </div>
              
              <div class="flex items-center justify-between pt-4 border-t border-border">
                <span class="text-xs text-gray-400">الاستهلاك</span>
                <span class="device-power text-sm font-bold transition-colors ${powerClass}">${d.isOn ? d.power : '0.0'} kWh</span>
              </div>
            </div>
          </div>
        `;
        
        mapView.innerHTML += `
          <div class="glass p-4 rounded-2xl flex items-center justify-between ${borderClass}">
             <div class="flex items-center gap-4">
                <div class="w-10 h-10 rounded-xl flex items-center justify-center ${iconBg}">
                  <i class="fa-solid ${d.icon}"></i>
                </div>
                <div>
                   <p class="font-bold">${d.name}</p>
                   <p class="text-xs text-gray-400">${d.room}</p>
                </div>
             </div>
             <button onclick="toggleDeviceDB('${d.id}')" class="w-12 h-6 rounded-full transition-colors flex items-center px-1 ${toggleBg}">
                <div class="w-4 h-4 rounded-full bg-white shadow-sm transition-transform duration-300 ${knobClass}"></div>
             </button>
          </div>
        `;
      });
      
      updateHeader();
    }

    function toggleDeviceDB(id) {
      window.db.toggleDevice(id);
      renderDevices();
    }

    function deleteDeviceDB(id) {
      if(confirm('هل أنت متأكد من حذف هذا الجهاز؟')) {
        window.db.deleteDevice(id);
        renderDevices();
      }
    }

    function updateHeader() {
      const devices = window.db.getDevices();
      let totalPower = 0;
      devices.forEach(d => { if(d.isOn) totalPower += d.power; });
      const powerEl = document.querySelector('p.text-neon');
      if(powerEl) powerEl.innerText = totalPower.toFixed(2) + ' kWh';
    }

    // Modal Logic
    const addModal = document.getElementById('addModal');
    const modalContent = document.getElementById('modalContent');
    const scanState = document.getElementById('scanState');
    const foundState = document.getElementById('foundState');
    const doneState = document.getElementById('doneState');
    const scanText = document.getElementById('scanText');

    function startScan() {
      scanState.classList.remove('hidden');
      foundState.classList.add('hidden');
      doneState.classList.add('hidden');
      scanText.innerText = "جاري البحث عن أجهزة قريبة...";
      scanText.className = "text-gray-400";

      addModal.classList.remove('hidden');
      setTimeout(() => modalContent.classList.remove('opacity-0', 'scale-95'), 50);

      setTimeout(() => {
        scanState.classList.add('hidden');
        foundState.classList.remove('hidden');
        foundState.classList.replace('scale-0', 'scale-100');
        scanText.innerText = "تم العثور على جهاز جديد";
        scanText.className = "font-bold text-lg text-[#38bdf8]";
      }, 2000);

      setTimeout(() => {
        foundState.classList.add('hidden');
        doneState.classList.remove('hidden');
        doneState.classList.replace('scale-0', 'scale-100');
        scanText.innerText = "تمت الإضافة بنجاح!";
        scanText.className = "font-bold text-lg text-green-500";
        
        window.db.addDevice({
          name: 'جهاز ذكي جديد ' + Math.floor(Math.random()*100),
          room: 'مساحة جديدة',
          power: 0.5,
          isOn: false,
          icon: 'fa-plug'
        });
        
        renderDevices();

        setTimeout(() => closeModal(), 1500);
      }, 4000);
    }

    function closeModal() {
      modalContent.classList.add('opacity-0', 'scale-95');
      setTimeout(() => addModal.classList.add('hidden'), 300);
    }

    document.addEventListener('DOMContentLoaded', () => {
      renderDevices();
    });
  </script>
</body>"""

# Try to remove any redundant db.js script tags if they already exist from inject_db.py
content = re.sub(r'<script src="js/db\.js"></script>\n\s*', '', content)
content = re.sub(r'<script src="js/main\.js"></script>\s*<script>.*?</script>\s*</body>', script_replacement, content, flags=re.DOTALL)

with open(html_path, 'w', encoding='utf-8') as f:
    f.write(content)
print("dashboard_devices updated")
