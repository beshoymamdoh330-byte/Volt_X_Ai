import re

html_path = 'dashboard_billing.html'
with open(html_path, 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Add jsPDF to <head>
if 'jspdf.umd.min.js' not in content:
    content = content.replace('<!-- Chart.js -->', '<script src="https://cdnjs.cloudflare.com/ajax/libs/jspdf/2.5.1/jspdf.umd.min.js"></script>\n  <!-- Chart.js -->')

# 2. Add renderBills and downloadBillPDF logic to the script section
js_logic = """
    // --- Billing History & PDF Logic ---
    function renderBills() {
      const billsList = document.getElementById('billsList');
      if(!billsList) return;
      
      const bills = window.db ? window.db.getBills() : [
        { id: 'b1', month: 'أبريل', date: '2025-04-10', amount: 380, status: 'paid', paymentMethod: 'Instapay' },
        { id: 'b2', month: 'مارس', date: '2025-03-10', amount: 410, status: 'paid', paymentMethod: 'Fawry' },
        { id: 'b3', month: 'فبراير', date: '2025-02-10', amount: 350, status: 'paid', paymentMethod: 'كاش' }
      ];

      billsList.innerHTML = '';
      bills.forEach(b => {
        const isPaid = b.status === 'paid';
        const statusClass = isPaid ? 'bg-green-500/20 text-green-500' : 'bg-amber-400/20 text-amber-400';
        const iconClass = isPaid ? 'fa-check' : 'fa-clock';
        const statusText = isPaid ? 'مدفوعة' : 'مستحقة';
        
        billsList.innerHTML += `
          <div class="flex flex-wrap items-center justify-between p-4 rounded-2xl bg-[oklch(0.2_0.02_250)]/30 hover:bg-[oklch(0.2_0.02_250)] transition border border-border/50 gap-4">
            <div class="flex items-center gap-4">
              <div class="w-12 h-12 rounded-xl bg-card flex items-center justify-center text-xl shadow-inner">
                📄
              </div>
              <div>
                <p class="font-bold text-lg">فاتورة ${b.month}</p>
                <p class="text-xs text-gray-400">${b.date} • ${b.paymentMethod || 'غير محدد'}</p>
              </div>
            </div>
            
            <div class="flex items-center gap-6">
              <div class="text-right">
                <p class="font-black text-xl">${b.amount} ج.م</p>
                <div class="flex items-center gap-1 text-xs justify-end mt-1 ${statusClass} px-2 py-0.5 rounded-full w-fit ml-auto">
                  <i class="fa-solid ${iconClass}"></i> ${statusText}
                </div>
              </div>
              <button onclick="downloadBillPDF('${b.month}', ${b.amount}, '${b.date}')" class="w-10 h-10 rounded-full bg-[#38bdf8]/10 text-[#38bdf8] hover:bg-[#38bdf8] hover:text-black transition flex items-center justify-center shadow-glow" title="تنزيل PDF">
                <i class="fa-solid fa-download"></i>
              </button>
            </div>
          </div>
        `;
      });
      translatePage(); // Re-apply translations if needed
    }

    function downloadBillPDF(month, amount, date) {
      const { jsPDF } = window.jspdf;
      const doc = new jsPDF();
      
      // Simple layout
      doc.setFillColor(56, 189, 248); // sky blue
      doc.rect(0, 0, 210, 40, 'F');
      
      doc.setTextColor(255, 255, 255);
      doc.setFontSize(24);
      doc.text("Volt x AI - Invoice", 105, 25, null, null, "center");
      
      doc.setTextColor(0, 0, 0);
      doc.setFontSize(14);
      doc.text("Bill Details:", 20, 60);
      
      doc.setFontSize(12);
      doc.text("Month: " + month, 20, 75);
      doc.text("Date: " + date, 20, 85);
      doc.text("Amount Due: " + amount + " EGP", 20, 95);
      doc.text("Status: PAID", 20, 105);
      
      doc.setLineWidth(0.5);
      doc.line(20, 120, 190, 120);
      
      doc.setFontSize(10);
      doc.setTextColor(150, 150, 150);
      doc.text("Thank you for using Volt x AI smart energy management.", 105, 140, null, null, "center");

      // Download
      doc.save("Volt_Invoice_" + month + ".pdf");
    }

    document.addEventListener('DOMContentLoaded', () => {
      renderBills();
    });
"""

# Insert js_logic inside the <script> block, preferably right before Chart.js logic
if 'function renderBills()' not in content:
    content = content.replace('// Chart.js Setup for Forecast', js_logic + '\n\n    // Chart.js Setup for Forecast')

with open(html_path, 'w', encoding='utf-8') as f:
    f.write(content)

print("Billing History & PDF download feature injected.")
