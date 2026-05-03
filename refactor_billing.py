import os
import re

html_path = 'dashboard_billing.html'
with open(html_path, 'r', encoding='utf-8') as f:
    content = f.read()

# Replace the history list
content = re.sub(r'(<h2 class="font-display font-bold text-xl mb-4">السجل الكامل</h2>\s*<div class="space-y-2").*?(?=</div>\s*</div>\s*</div>\s*</main>)', r'\1 id="billsList">', content, flags=re.DOTALL)

# Find the "دفع الفاتورة الآن" button and add onclick
content = content.replace('class="w-full py-4 rounded-xl bg-gradient-electric', 'onclick="payCurrentBill()" id="payBtn" class="w-full py-4 rounded-xl bg-gradient-electric')

script_replacement = """  <script src="js/db.js"></script>
  <script src="js/main.js"></script>
  <script>
    function renderBills() {
      const bills = window.db.getBills();
      const billsList = document.getElementById('billsList');
      billsList.innerHTML = '';
      
      let unpaidBill = null;

      bills.forEach(b => {
        if(b.status === 'unpaid') unpaidBill = b;
        
        const isPaid = b.status === 'paid';
        const iconBg = isPaid ? 'bg-[#38bdf8]/20 text-[#38bdf8]' : 'bg-amber-400/20 text-amber-400';
        const icon = isPaid ? 'fa-circle-check' : 'fa-clock';
        const statusText = isPaid ? 'دُفعت' : 'استحقاق';

        billsList.innerHTML += `
          <div class="flex items-center gap-4 p-4 rounded-xl hover:bg-[oklch(0.2_0.02_250)/0.5] transition">
            <div class="w-11 h-11 rounded-xl flex items-center justify-center flex-shrink-0 ${iconBg}">
              <i class="fa-solid ${icon} text-xl"></i>
            </div>
            <div class="flex-1 min-w-0">
              <p class="font-bold">${b.month}</p>
              <p class="text-xs text-gray-400">INV-${b.id} ${isPaid ? '· تم الدفع' : ''}</p>
            </div>
            <div class="text-left">
              <p class="font-display font-black text-lg">${b.amount} ج</p>
              <p class="text-xs text-gray-400">${statusText} ${b.dueDate}</p>
            </div>
            <button class="p-2 rounded-lg hover:bg-muted transition text-gray-400" title="تحميل PDF">
              <i class="fa-solid fa-download"></i>
            </button>
          </div>
        `;
      });
      
      // Update top card
      const payBtn = document.getElementById('payBtn');
      const amountEl = document.querySelector('.text-5xl.font-display.font-black');
      
      if(unpaidBill) {
        if(amountEl) amountEl.innerText = unpaidBill.amount;
        if(payBtn) {
           payBtn.innerHTML = 'دفع الفاتورة الآن <i class="fa-solid fa-arrow-left mt-1"></i>';
           payBtn.classList.remove('opacity-50', 'cursor-not-allowed');
           payBtn.onclick = () => {
             window.db.payBill(unpaidBill.id);
             renderBills();
             alert('تم الدفع بنجاح! شكراً لك. تمت إضافة 50 نقطة لرصيدك.');
           };
        }
      } else {
        if(amountEl) amountEl.innerText = '0';
        if(payBtn) {
           payBtn.innerHTML = 'لا توجد فواتير مستحقة';
           payBtn.classList.add('opacity-50', 'cursor-not-allowed');
           payBtn.onclick = null;
        }
      }
    }

    document.addEventListener('DOMContentLoaded', () => {
      renderBills();
    });
  </script>
</body>"""

content = re.sub(r'<script src="js/db\.js"></script>\n\s*', '', content)
content = re.sub(r'<script src="js/main\.js"></script>\s*</body>', script_replacement, content, flags=re.DOTALL)

with open(html_path, 'w', encoding='utf-8') as f:
    f.write(content)
print("dashboard_billing updated")
