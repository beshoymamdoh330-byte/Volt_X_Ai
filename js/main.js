// main.js - Core functionality for Volt x AI Vanilla
console.log('Volt x AI - Vanilla HTML/CSS/JS Initialized');

document.addEventListener('DOMContentLoaded', () => {
  // --- 1. User Persistence ---
  const storedName = localStorage.getItem('volt_username');
  if (storedName) {
    // Update name in sidebar
    const nameEls = document.querySelectorAll('aside .flex-1.min-w-0 p.font-bold.text-sm.truncate');
    nameEls.forEach(el => {
      // Don't override if it's the admin specific text and user is not admin
      if(el.textContent.includes('مدير النظام') && storedName.toLowerCase() !== 'admin' && storedName.toLowerCase() !== 'beshoy') {
         // Keep admin text
      } else {
         el.textContent = storedName;
      }
    });

    // Update greeting in dashboard if it exists
    const greetingEl = document.querySelector('h1.text-2xl.md\\:text-4xl.font-display.font-black');
    if (greetingEl && greetingEl.textContent.includes('أهلاً')) {
      greetingEl.innerHTML = `أهلاً، ${storedName}! ⚡`;
    }
  }

  
  // --- 2. Theme Toggle (Dark/Light) ---
  const themeToggleBtns = document.querySelectorAll('.theme-toggle-btn');
  const body = document.body;
  
  function applyTheme(isLight) {
    if (isLight) {
      body.classList.add('light-theme');
      themeToggleBtns.forEach(btn => {
        const icon = btn.querySelector('i');
        if(icon) {
          icon.classList.replace('fa-moon', 'fa-sun');
          // Optional: Make the button look active
          btn.classList.add('text-amber-400');
        }
      });
    } else {
      body.classList.remove('light-theme');
      themeToggleBtns.forEach(btn => {
        const icon = btn.querySelector('i');
        if(icon) {
          icon.classList.replace('fa-sun', 'fa-moon');
          btn.classList.remove('text-amber-400');
        }
      });
    }
  }

  // Check local storage for theme
  if (localStorage.getItem('volt_theme') === 'light') {
    applyTheme(true);
  } else {
    applyTheme(false);
  }

  themeToggleBtns.forEach(btn => {
    btn.addEventListener('click', () => {
      const isLight = !body.classList.contains('light-theme');
      localStorage.setItem('volt_theme', isLight ? 'light' : 'dark');
      applyTheme(isLight);
    });
  });

  // --- 3. Language Toggle (Translation Engine) ---
  const langToggleBtns = document.querySelectorAll('button[title="Language"]');
  
  const translations = {
    "توفير": "to provide",
    "نوع الجهاز الطبي": "Type of medical device",
    "قلل انبعاثات الكربون وحافظ على البيئة": "Reduce carbon emissions and preserve the environment",
    "أهلاً، أحمد! ⚡": "Hello, Ahmed! ⚡",
    "سيد البرودة": "Master of coldness",
    "السعة الكلية": "Total capacity",
    "نمط مكتشف حديثاً": "A newly discovered pattern",
    "المرفقات": "Attachments",
    "تحصيل منزلي": "Home Collection",
    "النقاط": "Points",
    "تحكم في أجهزتك لتقليل استهلاكك": "Control your devices to reduce your consumption",
    "الاستهلاك (kWh)": "Consumption (kWh)",
    "✓ مكتمل": "✓ Complete",
    "اختر نوع حسابك لتخصيص تجربتك في إدارة استهلاكك": "Choose your account type to customize your experience managing your consumption",
    "حساب جديد": "New account",
    "التواصل الجماعي": "Mass Communication",
    "12 ص": "12 p",
    "تكييف الصالة": "Living Room AC",
    "تحكم بأجهزة المؤسسة": "Control organization devices",
    "الجميع (تنبيه عام)": "Everyone (general alert)",
    "محاكي الأجهزة (Appliance Simulator)": "Appliance Simulator",
    "رسالة جديدة": "New Message",
    "آخر الحملات": "Recent Campaigns",
    "استهلاك الشهر": "Monthly Usage",
    "الذكاء والابتكار": "Intelligence & Innovation",
    "موفر": "Provided",
    "إنشاء حساب": "Create an account",
    "خريطة المكان": "Place Map",
    "• غسيل وكوي بعد 12 منتصف الليل": "• Washing and ironing after 12 midnight",
    "📅 موعد الاستحقاق: 10 مايو 2025": "📅 Due date: May 10, 2025",
    "150 ج": "150 EGP",
    "شوف كم هتوفر سنوياً لو غيّرت أجهزتك لـ Inverter": "See how much you will save annually if you change your devices to an inverter",
    "مصنع": "factory",
    "نظرة عامة على المنظومة": "System overview",
    "جهاز تنفس صناعي": "A respirator",
    "سجل الحالات": "Case record",
    "التحصيل والماليات": "Revenue & Finance",
    "أعلى وقت ذروة": "Highest peak time",
    "خسائر مقدّرة": "Estimated losses",
    "إرسال تنبيهات جماعية ورسائل مخصصة حسب السلوك": "Send mass alerts and personalized messages based on behavior",
    "الصالة": "Living Room",
    "شبكة": "Grid",
    "الإعدادات": "Settings",
    "التنبؤ بالفاتورة (الذكاء الاصطناعي)": "Invoice Forecasting (AI)",
    "دفع فاتورة الشهر": "Pay your monthly bill",
    "الجدولة الذكية نشطة": "Smart Scheduling Active",
    "شيل السخان الكهربائي للساعة 5 ص — توفير 60 ج.م": "Turn off the electric heater at 5 a.m. — save 60 EGP",
    "13,770 ج.م": "13,770 EGP",
    "فاتورة الشهر الحالي": "Current month's bill",
    "💡 اقتراح 2": "💡 Suggestion 2",
    "توقعات مدعومة بالذكاء الاصطناعي لإدارة القدرات وتفادي الانقطاعات": "AI-powered forecasts to manage capacity and avoid outages",
    "منزل / فرد": "House/individual",
    "إضاءة رئيسية": "Main lighting",
    "ملفك السلوكي بناءً على 90 يوم": "Your behavioral profile based on 90 days",
    "بلاغات التلاعب (Fraud)": "Fraud reports",
    "نقط": "point",
    "متوسط التوفير الوطني": "Average national saving",
    "مرفوض": "unacceptable",
    "الجار الرقمي 🌍": "Digital Neighbor 🌍",
    "استهلاك الشبكة الآن": "Network consumption now",
    "تسجيل الدخول": "Login",
    "استهلاكك المثالي العادل المتوقع": "Your ideal expected fair consumption",
    "إجمالي الاستهلاك اليوم": "Total consumption today",
    "مراجعة": "Review",
    "مكان عمل": "Workplace",
    "فئة الاستهلاك العالي": "High consumption category",
    "من أنت؟": "Who are you?",
    "نقطة · ≈": "point · ≈",
    "تفعيل وضع السفر": "Activate Vacation Mode",
    "المساحة (متر مربع)": "Area (square metres)",
    "الرئيسية": "Dashboard",
    "🔒 مقفل": "🔒 Locked",
    "غرفة 1": "Room 1",
    "تحويل بنكي": "Bank transfer",
    "المطبخ": "the kitchen",
    "فترة الاسترداد": "Recovery period",
    "إدارة": "administration",
    "التحصيل والماليات — Volt x AI": "Collections and Finance — Volt x AI",
    "استهلاك اليوم": "Today Usage",
    "أحمد": "Ahmed",
    "مراقبة الشبكة، الإيرادات، وسلوك المستهلكين": "Monitor network, revenue, and consumer behavior",
    "// Sidebar toggle logic const sidebar = document.getElementById('sidebar'); const overlay = document.getElementById('sidebarOverlay'); function toggleSidebar() { sidebar.classList.toggle('translate-x-full'); overlay.classList.toggle('hidden'); } // Away Mode Toggle let isAway = false; function toggleAway() { isAway = !isAway; const btn = document.getElementById('awayBtn'); const text = document.getElementById('awayText'); if (isAway) { btn.className = \"flex items-center gap-2 px-4 py-2.5 rounded-xl font-bold text-sm transition bg-[#38bdf8] text-black shadow-glow\"; text.innerText = \"وضع السفر مُفعل\"; } else { btn.className = \"flex items-center gap-2 px-4 py-2.5 rounded-xl font-bold text-sm transition glass hover:bg-card text-white\"; text.innerText = \"تفعيل وضع السفر\"; } } // Chart.js Setup document.addEventListener('DOMContentLoaded', function() { const ctx = document.getElementById('usageChart').getContext('2d'); const gradient = ctx.createLinearGradient(0, 0, 0, 300); gradient.addColorStop(0, 'rgba(56, 189, 248, 0.8)'); // primary color gradient.addColorStop(1, 'rgba(56, 189, 248, 0)'); new Chart(ctx, { type: 'line', data: { labels: ['12am', '4am', '8am', '12pm', '4pm', '8pm', '11pm'], datasets: [{ label: 'الاستهلاك (kWh)', data: [0.5, 0.3, 1.2, 2.5, 1.8, 3.2, 1.5], borderColor: '#38bdf8', backgroundColor: gradient, borderWidth: 3, fill: true, tension: 0.4, pointBackgroundColor: '#38bdf8', pointBorderColor: '#0a0a0a', pointBorderWidth: 2, pointRadius: 4, pointHoverRadius: 6 }] }, options: { responsive: true, maintainAspectRatio: false, color: '#a1a1aa', scales: { x: { grid: { display: false, drawBorder: false }, ticks: { color: '#a1a1aa', font: { family: 'Tajawal' } } }, y: { grid: { color: 'rgba(255, 255, 255, 0.1)', drawBorder: false }, ticks: { color: '#a1a1aa', font: { family: 'Tajawal' } } } }, plugins: { legend: { display: false }, tooltip: { backgroundColor: 'rgba(20, 20, 20, 0.9)', titleFont: { family: 'Tajawal', size: 14 }, bodyFont: { family: 'Tajawal', size: 14, weight: 'bold' }, padding: 12, borderColor: 'rgba(255, 255, 255, 0.1)', borderWidth: 1, displayColors: false } } } }); });": "// Sidebar toggle logic const sidebar = document. getElementById('sidebar'); const overlay = document. getElementById('sidebarOverlay'); function toggleSidebar() { sidebar.classList.toggle('translate-x-full'); overlay.classList.toggle('hidden'); } // Away Mode Toggle let isAway = false; function toggleAway() { isAway = !isAway; const btn = document. getElementById('awayBtn'); const text = document. getElementById('awayText'); if (isAway) { btn. className = \"flex items-center gap-2 px-4 py-2.5 rounded-xl font-bold text-sm transition bg-[#38bdf8] text-black shadow-glow\"; text.innerText = \"Travel mode activated\"; } else { btn. className = \"flex items-center gap-2 px-4 py-2.5 rounded-xl font-bold text-sm transition glass hover:bg-card text-white\"; text.innerText = \"Activate travel mode\"; } } // Chart.js Setup document.addEventListener('DOMContentLoaded', function() { const ctx = document.getElementById('usageChart').getContext('2d'); const gradient = ctx.createLinearGradient(0, 0, 0, 300); gradient.addColorStop(0, 'rgba(56, 189, 248, 0.8)'); // primary color gradient. addColorStop(1, 'rgba(56, 189, 248, 0)'); new Chart(ctx, { type: 'line', data: { labels: ['12am', '4am', '8am', '12pm', '4pm', '8pm', '11pm'], datasets: [{ label: 'Consumption (kWh)', data: [0.5, 0.3, 1.2, 2.5, 1.8, 3.2, 1.5], borderColor: '#38bdf8', backgroundColor: gradient, borderWidth: 3, fill: true, tension: 0.4, pointBackgroundColor: '#38bdf8', pointBorderColor: '#0a0a0a', pointBorderWidth: 2, pointRadius: 4, pointHoverRadius: 6 }] }, options: { responsive: true, maintainAspectRatio: false, color: '#a1a1aa', scales: { x: { grid: { display: false, drawBorder: false }, ticks: { color: '#a1a1aa', font: { family: 'Tajawal' } } }, y: { grid: { color: 'rgba(255, 255, 255, 0.1)', drawBorder: false }, ticks: { color: '#a1a1aa', font: { family: 'Tajawal' } } } }, plugins: { legend: { display: false }, tooltip: { backgroundColor: 'rgba(20, 20, 20, 0.9)', titleFont: { family: 'Tajawal', size: 14 }, bodyFont: { family: 'Tajawal', size: 14, weight: 'bold' }, padding: 12, borderColor: 'rgba(255, 255, 255, 0.1)', borderWidth: 1, displayColors: false } } } });",
    "حمام": "bathroom",
    "إدارة أجهزتك الذكية ومراقبة استهلاكها": "Manage your smart devices and monitor consumption",
    "اللوحات تعمل بكفاءة عالية ☀️": "The panels work very efficiently ☀️",
    "غسالة": "washing machine",
    "فودافون كاش": "Vodafone Cash",
    "• إطفاء التلفزيون من المفتاح": "• Turn off the TV from the switch",
    "التواصل الجماعي — Volt x AI": "Team Communication — Volt x AI",
    "أول أسبوع من التوفير بدون كسر التارجت.": "The first week of saving without breaking Target.",
    "حجم النظام (كيلو واط)": "System size (kW)",
    "نظام المكافآت 🎁": "Rewards system 🎁",
    "تأمين الحالات": "Insurance cases",
    "الفواتير": "Invoices",
    "50 ج": "50 EGP",
    "تأكيد كلمة المرور": "Confirm password",
    "الحمل الحالي": "Current load",
    "12,400 مستخدم وصلوا لمستوى \"خبير\" — أرسل لهم مكافأة.": "12,400 users have reached “Expert” level — send them a reward.",
    "الكل": "everyone",
    "إرسال الآن": "Send Now",
    "حاسبة التوفير": "Savings calculator",
    "مثال: 8": "Example: 8",
    "فيلا": "villa",
    "جهاز شفط": "Suction device",
    "قلل اعتمادك على الشبكة الكهربائية": "Reduce your dependence on the electrical grid",
    "الذكاء الاصطناعي": "artificial intelligence",
    "مراجعة واعتماد طلبات المرضى لأجهزة دعم الحياة لتجنب قطع التيار": "Review and approve patient requests for life support devices to avoid power outages",
    "سجّل الأجهزة الطبية لضمان استهلاك مستقر بدون عقوبات": "Register medical devices to ensure stable consumption without penalties",
    "أهلاً": "Hello",
    "طلب جديد": "New order",
    "الرئيسية (لوحة التحكم)": "Home (control panel)",
    "قديم": "old",
    "توزيع الأحمال على مدار الساعة": "Load distribution around the clock",
    "kWh/يوم": "kWh/day",
    "سيتم إطفاء جميع التكييفات تلقائياً الساعة 6:00 مساءً لتوفير الطاقة.": "All air conditioners will automatically turn off at 6:00 pm to save energy.",
    "فاتح": "light",
    "مستوى خبير 🌟": "Expert level 🌟",
    "تلفزيون": "TV",
    "المستخدمون النشطون": "Active users",
    "تم الموافقة": "Approved",
    "بنهاية الشهر": "By the end of the month",
    "💰 توفير مالي": "💰 Financial saving",
    "kWh / شهر": "kWh/month",
    "🎉 احتفاء بالموفرين": "🎉 Celebrating savers",
    "جهاز غسيل كلوي": "Kidney dialysis machine",
    "كل الحالات": "All cases",
    "الفواتير والدفع 💳": "Billing and payment 💳",
    "مكتب/شركة": "Office/company",
    "شجرة تعادل توفيرك": "A tree is equivalent to your saving",
    "تسجيل الدخول — Volt x AI": "Log in — Volt x AI",
    "الاستهلاك": "Consumption",
    "التوقع اليوم": "Prediction today",
    "المستندات المطلوبة": "Required documents",
    "الطلبات المعلقة": "Pending orders",
    "تواصل معنا للحصول على استشارة مجانية وعروض خاصة": "Contact us for a free consultation and special offers",
    "الخطوة 2 من 2": "Step 2 of 2",
    "تحليلات سريعة": "Quick analytics",
    "اضغط أو اسحب الملفات هنا": "Click or drag files here",
    "دخول": "entrance",
    "حالات هذا الشهر": "Cases this month",
    "حالة التحصيل حسب المنطقة": "Attainment status by region",
    "المريض": "the patient",
    "مطبخ": "kitchen",
    "setTimeout(() => { if(typeof Chart !== 'undefined') { const loadCtx = document.getElementById('loadChart').getContext('2d'); new Chart(loadCtx, { type: 'line', data: { labels: ['12am', '4am', '8am', '12pm', '4pm', '8pm', '11pm'], datasets: [ { label: 'اليوم', data: [12, 11, 15, 18, 19, 21.8, 16], borderColor: '#facc15', backgroundColor: 'rgba(250, 204, 21, 0.1)', borderWidth: 3, fill: true, tension: 0.4 }, { label: 'الأمس', data: [11.5, 10.8, 14, 17.5, 18.2, 20.5, 15.5], borderColor: 'oklch(0.4 0.05 250)', borderWidth: 2, borderDash: [5, 5], tension: 0.4 } ] }, options: { responsive: true, maintainAspectRatio: false, plugins: { legend: { display: false } }, scales: { y: { grid: { color: 'rgba(255,255,255,0.05)' }, border: { display: false } }, x: { grid: { display: false }, border: { display: false } } } } }); const catCtx = document.getElementById('categoryChart').getContext('2d'); new Chart(catCtx, { type: 'doughnut', data: { labels: ['المنازل', 'التجاري', 'الصناعي'], datasets: [{ data: [45, 25, 30], backgroundColor: ['#38bdf8', '#facc15', 'oklch(0.7 0.22 25)'], borderWidth: 0, hoverOffset: 4 }] }, options: { responsive: true, maintainAspectRatio: false, plugins: { legend: { position: 'bottom', labels: { color: '#9ca3af', padding: 20 } } }, cutout: '75%' } }); } }, 100);": "setTimeout(() => { if(typeof Chart !== 'undefined') { const loadCtx = document.getElementById('loadChart').getContext('2d'); new Chart(loadCtx, { type: 'line', data: { labels: ['12am', '4am', '8am', '12pm', '4pm', '8pm', '11pm'], datasets: [ { label: 'Today', data: [12, 11, 15, 18, 19, 21.8, 16], borderColor: '#facc15', backgroundColor: 'rgba(250, 204, 21, 0.1)', borderWidth: 3, fill: true, tension: 0.4 }, { label: 'Yesterday', data: [11.5, 10.8, 14, 17.5, 18.2, 20.5, 15.5], borderColor: 'oklch(0.4 0.05 250)', borderWidth: 2, borderDash: [5, 5], tension: 0.4 } ] }, options: { responsive: true, maintainAspectRatio: false, plugins: { legend: { display: false } }, scales: { y: { grid: { color: 'rgba(255,255,255,0.05)' }, border: { display: false } }, x: { grid: { display: false }, border: { display: false } } } } }); document.getElementById('categoryChart').getContext('2d'); new Chart(catCtx, { type: 'doughnut', data: { labels: ['Household', 'Commercial', 'Industrial'], datasets: [{ data: [45, 25, 30], backgroundColor: ['#38bdf8', '#facc15', 'oklch(0.7) 0.22 25)'], borderWidth: 0, hoverOffset: 4 }] }, options: { responsive: true, maintainAspectRatio: false, plugins: { legend: { position: 'bottom', labels: { color: '#9ca3af', padding: 20 } } }, cutout: '75%' } } }, 100);",
    "كشف التلاعب والاحتيال": "Detect manipulation and fraud",
    "100 ج": "100 EGP",
    "ليس لديك حساب؟": "Don't have an account?",
    "تلاعب في العداد": "Meter Tampering",
    "مكتب": "office",
    "الحمل الذروي المتوقع": "Expected peak load",
    "الاستمرار على درجة حرارة 25° لمدة شهر.": "Continue at 25° for a month.",
    "⚠️ أعلى بـ 22% من شهر الماضي": "⚠️ 22% higher than last month",
    "مثال: 120": "Example: 120",
    "إيرادات الشهر": "Monthly revenue",
    "ذكي": "tasty",
    "لو كملت بنفس النمط الحالي، فاتورتك المتوقعة هتكون:": "If you continue in the same current pattern, your expected bill will be:",
    "نوع العقار": "Property type",
    "المظهر": "Appearance",
    "لا توجد أجهزة مضافة.": "No added devices.",
    "ذروة محتملة 7م": "Possible peak 7m",
    "رقم الحساب أو الهاتف": "Account or phone number",
    "توقع فاتورة الشهر": "Monthly Bill Forecast",
    "المبلغ المراد سحبه": "The amount to be withdrawn",
    "الرقم القومي": "National number",
    "الطاقة الشمسية ☀️": "Solar energy ☀️",
    "↓ 0.2% تحسن عن أمس": "↓ 0.2% improvement from yesterday",
    "مركز الرسائل والتحفيز": "Message and motivation center",
    "المناطق المهددة": "Threatened areas",
    "5.4 سنة": "5.4 years",
    "قيد المراجعة": "Under review",
    "شريحتك الحالية": "Current Tier",
    "إجراء": "procedure",
    "حدد هدفك والنظام يبني خطة يومية تلقائيًا": "Set your goal and the system automatically builds a daily plan",
    "استهلاك حالي": "Current Usage",
    "إنستاباي": "Instabay",
    "لوحة الشرف (Leaderboard)": "Leaderboard",
    "1 ك.و": "1 KW",
    "مؤشر تفاصيل السعات": "Capacity details indicator",
    "الطاقة الشمسية": "Solar energy",
    "السعة المتاحة": "Available capacity",
    "أو استخدم نقاطك في": "Or use your points to...",
    "إلى مستوى 5": "To level 5",
    "غرفة المعيشة": "Living Room",
    "4 ص": "4 p",
    "حرجة": "Critical",
    "نمط شائع": "Popular style",
    "412 ج.م": "412 EGP",
    "استخدم الأجهزة الكبيرة بعد الساعة 11 مساءً": "Use large appliances after 11 p.m",
    "= 500 نقطة": "= 500 points",
    "💡 اقتراح 1": "💡 Suggestion 1",
    "عدد الأشخاص": "Number of people",
    "حالة": "condition",
    "منحنى الأحمال اليومي (مقارنة)": "Daily load curve (comparison)",
    "⚠️ خطر زيادة الحمل": "⚠️ Risk of increased pregnancy",
    "كما هو مدون في الفاتورة": "As stated on the invoice",
    "شقة": "apartment",
    "وفر المال وحافظ على البيئة مع الطاقة الشمسية!": "Save money and protect the environment with solar energy!",
    "192 ج": "192 c",
    "إجمالي المستهدف": "Total target",
    "هدف التوفير الشهري": "Monthly savings goal",
    "غرفة 2": "Room 2",
    "دقة النموذج": "Model accuracy",
    "تحكم ذكي. استهلاك أقل.": "Intelligent control. Less consumption.",
    "موافق": "OK",
    "// Sidebar toggle logic const sidebar = document.getElementById('sidebar'); const overlay = document.getElementById('sidebarOverlay'); function toggleSidebar() { sidebar.classList.toggle('translate-x-full'); overlay.classList.toggle('hidden'); } // Leaderboard Data const leaderboard = [ { name: \"عائلة محمود\", region: \"التجمع الخامس\", savings: 35, points: 2400 }, { name: \"أحمد سيد\", region: \"التجمع الخامس\", savings: 28, points: 2100 }, { name: \"د. هاني\", region: \"التجمع الخامس\", savings: 25, points: 1950 }, { name: \"أنت\", region: \"التجمع الخامس\", savings: 22, points: 1920 }, { name: \"م. طارق\", region: \"التجمع الخامس\", savings: 18, points: 1600 }, { name: \"عائلة حسن\", region: \"التجمع الخامس\", savings: 15, points: 1450 } ]; document.addEventListener('DOMContentLoaded', () => { const list = document.getElementById('leaderboardList'); leaderboard.forEach((user, i) => { const bgClass = i": "// Sidebar toggle logic const sidebar = document. getElementById('sidebar'); const overlay = document. getElementById('sidebarOverlay'); function toggleSidebar() { sidebar.classList.toggle('translate-x-full'); overlay.classList.toggle('hidden'); } // Leaderboard Data const leaderboard = [ { name: \"Mahmoud Family\", region: \"Fifth Settlement\", savings: 35, points: 2400 }, { name: \"Ahmed Sayed\", region: \"Fifth Settlement\", savings: 28, points: 2100 }, { name: \"Dr. Hani\", region: \"Fifth Settlement\",: 25, points: 1950 }, { name: \"You\", region: \"Fifth Settlement\", savings: 22, points: 1920 }, { name: \"M. Tarek\", region: \"Fifth Settlement\", savings: 18, points: 1600 }, { name: \"Hassan Family\", region: \"Fifth Settlement\", savings: 15, points: 1450 } ]; document.addEventListener('DOMContentLoaded', () => { const list = document.getElementById('leaderboardList'); leaderboard.forEach((user, i) => { const bgClass = i",
    "لوحة تحكم الإدارة — Volt x AI": "Administration dashboard — Volt x AI",
    "التحليلات والمؤشرات": "Analytics & KPIs",
    "العربية": "Arabic",
    "7م – 9م": "7pm - 9pm",
    "أقصى مبلغ متاح: 192 ج.م": "Maximum amount available: 192 EGP",
    "🏆 للمركز الأول": "🏆 For first place",
    "1,560 ج.م": "1,560 EGP",
    "الجمهور المستهدف": "Target Audience",
    "حماية كاملة للحالات الطبية": "Complete protection for medical conditions",
    "النمط المكتشف": "Discovered pattern",
    "مراقبة دورة الإيرادات وأداء الفروع": "Monitoring the revenue cycle and branch performance",
    "سحب الرصيد (كاش)": "Withdrawal of balance (cash)",
    "CO₂ تم تجنبها": "CO₂ avoided",
    "متابعة التحصيل والماليات": "Follow up on collections and finances",
    "من أصل 15 مستخدم في منطقتك": "Out of 15 users in your area",
    "ساعات التشغيل اليومية": "Daily operating hours",
    "الأجهزة الذكية": "Smart Devices",
    "إضافة جهاز جديد": "Add New Device",
    "رفع المستندات يتم مراجعته خلال 48 ساعة. بعد الموافقة، يضاف الاستهلاك الإضافي للأجهزة الطبية تلقائيًا للهدف الشهري.": "Documents uploaded will be reviewed within 48 hours. After approval, additional medical device consumption is automatically added to the monthly goal.",
    "أخرى": "Other",
    "ثلاجة أنسولين / أدوية": "Insulin/medication refrigerator",
    "شحن كارت التموين": "Recharge the ration card",
    "📋 خطتك اليومية المقترحة:": "📋 Your suggested daily plan:",
    "منطقة ذروة عالية": "High peak area",
    "مستوى 4": "Level 4",
    "الإنجازات والأوسمة": "Achievements and honors",
    "صالة": "Lounge",
    "كلمة المرور": "password",
    "هل تريد تركيب نظام شمسي؟": "Do you want to install a solar system?",
    "✅ تم طلب السحب بنجاح! سيصلك خلال 24 ساعة.": "✅ Withdrawal request completed successfully! It will arrive to you within 24 hours.",
    "سجل الاستثناءات الطبية": "Register of medical exceptions",
    "توفيرك السنوي المتوقع": "Your expected annual savings",
    "اسم صاحب العداد": "Name of the meter owner",
    "تسجيل الخروج": "Logout",
    "مقارنة بالجيران": "Compared to neighbors",
    "المكافآت": "Rewards",
    "تم الإرسال (نجاح)": "Sent (success)",
    "650 ج.م": "650 EGP",
    "ملتزم": "committed",
    "مدير النظام": "System administrator",
    "جهاز أكسجين": "Oxygen device",
    "سحب الرصيد": "Balance withdrawal",
    "مثال: مدينة نصر، القاهرة": "Example: Nasr City, Cairo",
    "344 ج.م": "344 EGP",
    "ذروة متوقعة": "Expected peak",
    "جيدة": "Good",
    "بومة الليل": "Night owl",
    "مقارنة الساعات": "Hourly Comparison",
    "تأجيل تشغيل الغسالة لما بعد منتصف الليل.": "Postponing running the washing machine until after midnight.",
    "البداية الخضراء": "Green start",
    "تاريخ الطلب": "Order date",
    "كفاءة الشبكة": "Network efficiency",
    "مؤشرات لحظية لاتخاذ القرار الحكومي": "Real-time indicators of government decision-making",
    "تحليلات ومؤشرات الأداء": "Analytics and performance indicators",
    "💡 اقتراح 3": "💡 Suggestion 3",
    "💡 نصائح للتفوق": "💡 Tips for excellence",
    "تم الاسترداد": "Recovered",
    "مرتفع": "high",
    "قارن نفسك بجيرانك في المنطقة وحاول تكون الأول في الترشيد!": "Compare yourself with your neighbors in the region and try to be the first to rationalize!",
    "أحمد محمود": "Ahmed Mahmoud",
    "كاش": "cash",
    "3 ك.و": "3 KW",
    "تم التحصيل": "Collection done",
    "إجمالي التوفير السنوي": "Total annual savings",
    "حول توفيرك لنقاط، كاش، أو سلع تموينية": "About saving points, cash, or grocery items",
    "بلكونة": "Balcony",
    "الاستثناءات الطبية": "Medical Exceptions",
    "الحالة": "the condition",
    "المنطقة (اختياري)": "Region (optional)",
    "10 ك.و": "10 KW",
    "محسوب على أساس نوع العقار، المساحة، وعدد الأشخاص": "Calculated based on property type, area, and number of people",
    "موفر ذكي": "Smart saver",
    "الإنتاج اليومي": "Daily production",
    "جاري البحث عن أجهزة قريبة...": "Searching for nearby devices...",
    "ثلاجة": "refrigerator",
    "حول نقاطك مباشرة لسلع تموينية إضافية": "Transfer your points directly for additional grocery items",
    "صلاحيات كاملة": "Full powers",
    "إرسال الطلب للمراجعة": "Submit the request for review",
    "معدل الفقد (Technical Loss)": "Technical Loss Rate",
    "سخان": "heater",
    "اكتب رسالتك هنا...": "Write your message here...",
    "الشبكة القومية": "National Grid",
    "🌿 صديق للبيئة": "🌿 Environmentally friendly",
    "الحالات الطبية — Volt x AI": "Medical conditions — Volt x AI",
    "سعر الكيلو واط (ج.م)": "Price per kilowatt (EGP)",
    "التنبؤ بالأحمال": "Load Forecasting",
    "نسبة التوفير": "Savings ratio",
    "اللغة": "the language",
    "داكن": "dark",
    "وفر حتى 60% من فواتير الكهرباء سنوياً": "Save up to 60% on electricity bills annually",
    "مثال: 4": "Example: 4",
    "متفاعل": "interactive",
    "🌱 فوائد الطاقة الشمسية": "🌱 Benefits of solar energy",
    "خصم مباشر من فاتورة الكهرباء القادمة": "Direct deduction from your next electricity bill",
    "🔌 طاقة مستقلة": "🔌 Independent energy",
    "كيلو واط": "kilowatt",
    "يتوقع النظام أن تصل فاتورتك إلى": "The system expects your invoice to arrive at",
    "// Sidebar toggle logic const sidebar = document.getElementById('sidebar'); const overlay = document.getElementById('sidebarOverlay'); function toggleSidebar() { sidebar.classList.toggle('translate-x-full'); overlay.classList.toggle('hidden'); } // Away Mode Toggle let isAway = false; function toggleAway() { isAway = !isAway; const btn = document.getElementById('awayBtn'); const text = document.getElementById('awayText'); if (isAway) { btn.className = \"flex items-center gap-2 px-4 py-2.5 rounded-xl font-bold text-sm transition bg-[#38bdf8] text-black shadow-glow\"; text.innerText = \"وضع السفر مُفعل\"; } else { btn.className = \"flex items-center gap-2 px-4 py-2.5 rounded-xl font-bold text-sm transition glass hover:bg-card text-white\"; text.innerText = \"تفعيل وضع السفر\"; } } // Chart.js Setup for Forecast document.addEventListener('DOMContentLoaded', function() { const ctx = document.getElementById('forecastChart').getContext('2d'); const gradientActual = ctx.createLinearGradient(0, 0, 0, 300); gradientActual.addColorStop(0, 'rgba(56, 189, 248, 0.8)'); // primary color gradientActual.addColorStop(1, 'rgba(56, 189, 248, 0)'); const gradientPredicted = ctx.createLinearGradient(0, 0, 0, 300); gradientPredicted.addColorStop(0, 'rgba(161, 161, 170, 0.2)'); // muted color gradientPredicted.addColorStop(1, 'rgba(161, 161, 170, 0)'); new Chart(ctx, { type: 'line', data: { labels: ['1', '5', '10', '15', '20', '25', '30'], datasets: [ { label: 'الفعلي', data: [12, 65, 140, 210, null, null, null], borderColor: '#38bdf8', backgroundColor: gradientActual, borderWidth: 3, fill: true, tension: 0.4, pointBackgroundColor: '#38bdf8', pointBorderColor: '#0a0a0a', pointBorderWidth: 2, pointRadius: 4, pointHoverRadius: 6 }, { label: 'المتوقع', data: [12, 60, 130, 195, 260, 325, 400], borderColor: '#a1a1aa', borderDash: [5, 5], backgroundColor: gradientPredicted, borderWidth: 2, fill: true, tension: 0.4, pointBackgroundColor: '#a1a1aa', pointBorderColor: '#0a0a0a', pointBorderWidth: 2, pointRadius: 0, pointHoverRadius: 4 } ] }, options: { responsive: true, maintainAspectRatio: false, color: '#a1a1aa', scales: { x: { grid: { display: false, drawBorder: false }, ticks: { color: '#a1a1aa', font: { family: 'Tajawal' } } }, y: { grid: { color: 'rgba(255, 255, 255, 0.1)', borderDash: [3, 3], drawBorder: false }, ticks: { color: '#a1a1aa', font: { family: 'Tajawal' } } } }, plugins: { legend: { display: true, labels: { color: '#a1a1aa', font: { family: 'Tajawal' } } }, tooltip: { backgroundColor: 'rgba(20, 20, 20, 0.9)', titleFont: { family: 'Tajawal', size: 14 }, bodyFont: { family: 'Tajawal', size: 14, weight: 'bold' }, padding: 12, borderColor: 'rgba(255, 255, 255, 0.1)', borderWidth: 1, displayColors: true } } } }); });": "// Sidebar toggle logic const sidebar = document. getElementById('sidebar'); const overlay = document. getElementById('sidebarOverlay'); function toggleSidebar() { sidebar.classList.toggle('translate-x-full'); overlay.classList.toggle('hidden'); } // Away Mode Toggle let isAway = false; function toggleAway() { isAway = !isAway; const btn = document. getElementById('awayBtn'); const text = document. getElementById('awayText'); if (isAway) { btn. className = \"flex items-center gap-2 px-4 py-2.5 rounded-xl font-bold text-sm transition bg-[#38bdf8] text-black shadow-glow\"; text.innerText = \"Travel mode activated\"; } else { btn. className = \"flex items-center gap-2 px-4 py-2.5 rounded-xl font-bold text-sm transition glass hover:bg-card text-white\"; text.innerText = \"Activate travel mode\"; } } // Chart.js Setup for Forecast document.addEventListener('DOMContentLoaded', function() { const ctx = document.getElementById('forecastChart').getContext('2d'); const gradientActual = ctx.createLinearGradient(0, 0, 0, 300); gradientActual.addColorStop(0, 'rgba(56, 189, 248, 0.8)'); // primary color gradientActual.addColorStop(1, 'rgba(56, 189, 248, 0)'); const gradientPredicted = ctx.createLinearGradient(0, 0, 0, 300); gradientPredicted.addColorStop(0, 'rgba(161, 161, 170, 0.2)'); '15', '20', '25', '30'], datasets: [ { label: 'Actual', data: [12, 65, 140, 210, null, null, null], borderColor: '#38bdf8', backgroundColor: gradientActual, borderWidth: 3, fill: true, tension: 0.4, pointBackgroundColor: '#38bdf8', pointBorderColor: '#0a0a0a', pointBorderWidth: 2, pointRadius: 4, pointHoverRadius: 6 }, { label: 'Expected', data: [12, 60, 130, 195, 260, 325, 400], borderColor: '#a1a1aa', borderDash: [5, 5], backgroundColor: gradientPredicted, borderWidth: 2, fill: true, tension: 0.4, pointBackgroundColor: '#a1a1aa', pointBorderColor: '#0a0a0a', pointBorderWidth: 2, pointRadius: 0, pointHoverRadius: 4 } ] }, options: { responsive: true, maintainAspectRatio: false, color: '#a1a1aa', scales: { '#a1a1aa', font: { family: 'Tajawal' } } } }, plugins: { legend: { display: true, labels: { color: '#a1a1aa', font: { family: 'Tajawal' } } }, tooltip: { backgroundColor: 'rgba(20, 20, 20, 0.9)', titleFont: { family: 'Tajawal', size: 14 }, bodyFont: { family: 'Tajawal', size: 14, weight: 'bold' }, padding: 12, borderColor: 'rgba(255, 255, 255, 0.1)', borderWidth: 1, displayColors: true } } } } });",
    "عالية": "High",
    "شغّل الغسالة الفجر بدلاً من الظهر — توفير 45 ج.م": "Run the washing machine at dawn instead of noon — save 45 EGP",
    "استهلاك ليلي غير مبرر": "Unjustified Night Usage",
    "التنبؤ بالأحمال — Volt x AI": "Load Forecasting — Volt x AI",
    "نمط صاعد": "Bullish pattern",
    "تم الحل": "Solved",
    "طرق الدفع المتاحة": "Available payment methods",
    "قوالب جاهزة": "Ready Templates",
    "احتمالية": "Probability",
    "نموذج AI يكتشف الأنماط الشاذة في الاستهلاك تلقائياً": "An AI model that automatically detects anomalous patterns in consumption",
    "استخدم نقاطك ←": "Use your points →",
    "ابدأ الرحلة 🚀": "Start the journey 🚀",
    "الموفرين (شكر ومكافأة)": "Providers (thanks and rewards)",
    "التحليلات والمؤشرات — Volt x AI": "Analytics and indicators — Volt x AI",
    "اختر الجهاز": "Select device",
    "إدارة Volt": "Volt management",
    "وضع التوفير الذكي": "Smart Saving Mode",
    "الحساب": "the account",
    "التوأم الرقمي للبيت": "The digital twin of the home",
    "11 م": "11 pm",
    "تقرير طبي + بطاقة + فاتورة الجهاز (PDF / JPG)": "Medical report + card + device invoice (PDF/JPG)",
    "• استخدام 70% من إضاءة الصالة": "• Use 70% of the hall’s lighting",
    "• تكييف 24° بدلاً من 20°": "• Air conditioning 24° instead of 20°",
    "السعة المستخدمة تقترب من 70%. أرسل تنبيه ترشيد جماعي.": "The used capacity is close to 70%. Send a mass rationing alert.",
    "ثلاجة أنسولين": "Insulin refrigerator",
    "📢 إجراءات مقترحة": "📢 Suggested actions",
    "✓ تم استلام طلبك. ستصلك نتيجة المراجعة خلال 48 ساعة.": "✓ Your order has been received. You will receive the review result within 48 hours.",
    "⚡ تجنب الذروة": "⚡ Avoid rush",
    "رصيد النقاط": "Points balance",
    "405 ك.و.س": "405 kWh",
    "الحمل الحالي مقابل السعة الكلية للشبكة": "Load current versus total network capacity",
    "غسيل": "laundry",
    "السجل الكامل": "Complete History",
    "4 م": "4 m",
    "8 ص": "8 p",
    "حافظ على استهلاك أقل من 280 ك.و.س شهرياً": "Maintain consumption of less than 280 kWh per month",
    "لوحة التحكم — Volt x AI": "Control panel — Volt x AI",
    "توفير اليوم": "Save today",
    "ارفع التكييف من 18° لـ 22° — توفير 95 ج.م": "Increase the air conditioning from 18° to 22° — saving EGP 95",
    "من خلال نظام شمسي بقدرة": "Through a solar system with capacity",
    "8 م": "8 m",
    "حساب شخصي • أهلاً بك مجدداً في Volt x AI": "Personal Account • Welcome back to Volt x AI",
    "12 م": "12 pm",
    "التوفير الشهري": "Monthly savings",
    "تصنيفك البيئي": "Your environmental rating",
    "احصل على عرض سعر": "Get a quote",
    "13.5 ك.و.س": "13.5 kWh",
    "400 ج.م": "400 EGP",
    "ترتيبك الحالي": "Your current ranking",
    "الحمل المتوقع": "Expected pregnancy",
    "احتياطي تشغيلي": "Operational reserve",
    "وسيلة السحب": "Withdrawal method",
    "سجل كامل بكل فواتيرك وطرق الدفع": "A complete history of all your invoices and payment methods",
    "التحكم في الأجهزة": "Device Control",
    "توقعات ذكية، توأم رقمي، ومحاكاة الأجهزة": "Smart forecasts, digital twin, and device simulation",
    "تكييف": "conditioning",
    "ادفع الآن": "Pay now",
    "اسم المستخدم": "user name",
    "7:00 مساءً": "7:00 pm",
    "متأخرات": "arrears",
    "تتبع استهلاك منزلك": "Track your home consumption",
    "طلباتي السابقة": "My previous requests",
    "محل": "place",
    "هبوط مفاجئ في الصيف": "Sudden decline in summer",
    "ج.م": "J.M",
    "موافق عليه": "approved",
    "احنا محتاجين بيانات بسيطة عن عقارك عشان نحسبلك «الاستهلاك المثالي العادل»": "We need simple data about your property in order to calculate the “ideal fair consumption” for you.",
    "المظهر (الوضع الداكن)": "Appearance (Dark Mode)",
    "العودة للرئيسية": "Back to main page",
    "الاسم الكامل": "full name",
    "التنبؤ بالأحمال (7 أيام)": "Load forecasting (7 days)",
    "بلاغات التلاعب — Volt x AI": "Fraud Reports — Volt x AI",
    "تعديل الجدولة": "Modify scheduling",
    "+85 ج.م": "+85 EGP",
    "إكمال البيانات — Volt x AI": "Data completion — Volt x AI",
    "اليوم": "today",
    "الخسارة المقدرة": "Estimated loss",
    "الجهاز": "Device",
    "عرض التفاصيل": "View details",
    "أنماط التلاعب": "Manipulation patterns",
    "توزيع الفئات": "Distribution of categories",
    "كفاءة التحصيل": "Collection efficiency",
    "الأمس": "yesterday",
    "غرفة النوم": "Bedroom",
    "مستخدم نشط": "Active user",
    "وقت الذروة الآن. يُنصح بتقليل الاستهلاك.": "Peak time now. It is recommended to reduce consumption.",
    "الحالات الطبية": "Medical Exceptions",
    "الإنتاج الشهري": "Monthly production",
    "إنتاج الطاقة الشمسية": "Solar Production",
    "بلاغات تلاعب": "Fraud reports",
    "نص الرسالة": "Message Body",
    "الفواتير والدفع": "Billing & Payment",
    "تنبؤات الذكاء الاصطناعي": "AI Forecasts",
    "سجل المكافآت": "Rewards History",
    "مقارنة مع الجيران": "Neighbors Comparison",
    "إدارة الطاقة الشمسية": "Solar Energy Mgmt",
    "إعدادات الحساب": "Account Settings",
    "لوحة التحكم": "Admin Dashboard",
    "بلاغات التلاعب": "Fraud Detection",
    "Nemo المساعد الذكي": "Nemo AI Assistant",
    "متصل الآن": "Online",
    "أنا Nemo. اسألني عن استهلاكك، فاتورتك، أو ترشيد الكهرباء.": "I'm Nemo. Ask me about your usage, bills, or saving tips.",
    "اكتب سؤالك هنا...": "Type your question here...",
    "إجمالي المستخدمين": "Total Users",
    "إجمالي الإيرادات": "Total Revenue",
    "الطاقة الموفرة": "Energy Saved",
    "حالات تلاعب محتملة": "Potential Fraud Cases",
    "نظرة عامة على النظام": "System Overview",
    "الخريطة الحرارية للاستهلاك": "Consumption Heatmap",
    "الأحياء الأعلى استهلاكاً": "Highest Consumption Areas",
    "أحدث الحركات المالية": "Recent Transactions",
    "دُفعت": "Paid",
    "استحقاق": "Due",
    "تصدير تقرير PDF": "Export PDF Report",
    "حالات التلاعب": "Fraud Cases",
    "المنطقة الصناعية": "Industrial Area",
    "وسط البلد": "Downtown",
    "أبريل": "April",
    "مارس": "March",
    "فبراير": "February",
    "يناير": "January",
    "محافظ إلكترونية": "E-Wallets",
    "دفع بالفيزا": "Pay via Visa",
    "دفع الفاتورة الآن": "Pay Bill Now",
    "فاتورة الشهر": "Monthly Bill",
    "المحقق الذكي: استهلاك غير طبيعي": "Smart Detective: Abnormal Usage",
    "اللوحات تعمل بكفاءة عالية": "Panels are operating highly efficiently",
    "تكييف الغرفة": "Room AC",
    "محاكي الأجهزة": "Appliance Simulator",
    "رفع طلب جديد": "Submit New Request",
    "الجار الرقمي": "Digital Neighbor",
    "مقارنة استهلاكك مع جيرانك لتحسين كفاءة الطاقة": "Compare your consumption with neighbors to improve efficiency",
    "نظام المكافآت": "Rewards System",
    "حوّل توفيرك إلى مكافآت حقيقية": "Turn your savings into real rewards",
    "نقاطك الحالية": "Your Current Points",
    "استبدل النقاط": "Redeem Points"
};
  
  let currentLang = localStorage.getItem('volt_lang') || 'ar';
  
  function applyLanguage(lang) {
    const isEn = lang === 'en';
    document.documentElement.setAttribute('dir', isEn ? 'ltr' : 'rtl');
    document.documentElement.setAttribute('lang', isEn ? 'en' : 'ar');
    
    // Switch positions for fixed elements if needed
    const chatbotContainer = document.getElementById('nemoChatbotContainer');
    const nemoToggleBtn = document.getElementById('nemoToggleBtn');
    if(chatbotContainer && nemoToggleBtn) {
       if(isEn) {
         chatbotContainer.classList.replace('right-6', 'left-6');
         nemoToggleBtn.classList.replace('right-0', 'left-0');
         chatbotContainer.style.transformOrigin = 'bottom left';
       } else {
         chatbotContainer.classList.replace('left-6', 'right-6');
         nemoToggleBtn.classList.replace('left-0', 'right-0');
         chatbotContainer.style.transformOrigin = 'bottom right';
       }
    }
    
    // Update buttons
    langToggleBtns.forEach(btn => {
      const span = btn.querySelector('span');
      if (span) span.textContent = isEn ? 'AR' : 'EN';
    });

    // Translate Text Nodes
    const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT, null, false);
    let node;
    while(node = walker.nextNode()) {
      const text = node.nodeValue.trim();
      if(text.length > 0) {
        if(isEn) {
          for(const [ar, en] of Object.entries(translations)) {
            if(text === ar) {
               node.parentElement.setAttribute('data-orig-ar', ar);
               node.nodeValue = node.nodeValue.replace(ar, en);
            }
          }
        } else {
          const orig = node.parentElement.getAttribute('data-orig-ar');
          if(orig) {
            for(const [ar, en] of Object.entries(translations)) {
               if(orig === ar && text.includes(en)) {
                 node.nodeValue = node.nodeValue.replace(en, ar);
               }
            }
          }
        }
      }
    }
    
    // Translate Placeholders
    const inputs = document.querySelectorAll('input[placeholder], textarea[placeholder]');
    inputs.forEach(input => {
      const orig = input.getAttribute('data-orig-placeholder') || input.getAttribute('placeholder');
      input.setAttribute('data-orig-placeholder', orig);
      
      let newPlace = orig;
      if(isEn) {
        for(const [ar, en] of Object.entries(translations)) {
          if(orig.includes(ar)) newPlace = newPlace.replace(ar, en);
        }
      } else {
        newPlace = orig;
      }
      input.setAttribute('placeholder', newPlace);
    });
  }

  // Apply on load
  if(currentLang === 'en') {
    applyLanguage('en');
  }

  langToggleBtns.forEach(btn => {
    btn.addEventListener('click', () => {
      currentLang = currentLang === 'ar' ? 'en' : 'ar';
      localStorage.setItem('volt_lang', currentLang);
      applyLanguage(currentLang);
    });
  });

});
