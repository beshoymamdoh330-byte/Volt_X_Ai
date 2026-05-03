import os
import re

html_path = 'admin_messages.html'
with open(html_path, 'r', encoding='utf-8') as f:
    content = f.read()

# Replace the stray <script> outside the body (which was injected poorly earlier)
# And the inner scripts
script_replacement = """  <script src="js/db.js"></script>
  <script src="js/main.js"></script>
  <script>
    const sidebar = document.getElementById('sidebar');
    const overlay = document.getElementById('sidebarOverlay');
    
    function toggleSidebar() {
      sidebar.classList.toggle('translate-x-full');
      overlay.classList.toggle('hidden');
    }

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

    function renderCampaigns() {
      const cc = document.getElementById('campaignsContainer');
      if(!cc) return;
      cc.innerHTML = '';
      
      const dbMsgs = window.db.getMessages();
      dbMsgs.forEach(m => {
        cc.innerHTML += `
          <div class="p-4 rounded-xl glass border-l-2 border-[#38bdf8]">
            <div class="flex items-center justify-between mb-1">
              <p class="font-bold text-sm text-gray-300">${m.title || 'إلى: الجميع'}</p>
              <span class="text-xs text-green-400 bg-green-400/10 px-2 py-0.5 rounded">تم الإرسال (نجاح)</span>
            </div>
            <p class="text-xs text-gray-500 mb-2"><i class="fa-regular fa-clock"></i> ${new Date(m.date).toLocaleString('ar-EG')}</p>
            <p class="text-sm text-gray-300">${m.body}</p>
          </div>
        `;
      });
    }

    const btn = document.getElementById('sendBtn');
    if(btn) {
      btn.onclick = () => {
        if(!textarea.value.trim()) return;
        
        // Save to DB so user sees it
        window.db.addMessage({
          title: "إشعار إداري",
          body: textarea.value.trim(),
          type: "info"
        });
        
        renderCampaigns();
        
        btn.innerHTML = `<i class="fa-solid fa-check"></i> تم الإرسال للمستخدمين`;
        btn.classList.replace('bg-gradient-electric', 'bg-green-400');
        btn.classList.add('text-black');
        setTimeout(() => {
          btn.innerHTML = `<i class="fa-solid fa-paper-plane"></i> إرسال الآن`;
          btn.classList.replace('bg-green-400', 'bg-gradient-electric');
          textarea.value = '';
        }, 2000);
      };
    }
    
    document.addEventListener('DOMContentLoaded', () => {
      renderCampaigns();
    });
  </script>
</body>
</html>"""

# Strip out everything from `<script src="js/db.js">` to the end of the file
content = re.sub(r'<script src="js/db\.js"></script>.*', script_replacement, content, flags=re.DOTALL)

with open(html_path, 'w', encoding='utf-8') as f:
    f.write(content)
print("admin_messages updated")
