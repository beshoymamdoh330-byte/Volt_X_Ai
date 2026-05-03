import re
import json

# --- 1. Colorful Light Theme (No Black/Gray) ---
css_path = 'css/style.css'
with open(css_path, 'r', encoding='utf-8') as f:
    css_content = f.read()

# I will replace the previous Clean Light Theme with a Colorful Light Theme
colorful_light_theme_css = """/* Colorful Light Mode (Sky & Green Tints, No Black/Gray) */
.light-theme {
  background-color: #f0f9ff !important; /* sky-50 */
  color: #0c4a6e !important; /* sky-900 */
}

/* Base text colors - NO BLACK OR GRAY */
.light-theme .text-white { color: #0c4a6e !important; }
.light-theme .text-gray-400,
.light-theme .text-gray-500,
.light-theme .text-gray-300 { color: #0369a1 !important; } /* sky-700 */
.light-theme .text-gray-600 { color: #0284c7 !important; } /* sky-600 */

/* Force all OKLCH dark backgrounds to White or Sky */
.light-theme [class*="bg-[oklch"],
.light-theme [class*="bg-\\[oklch"] {
  background-color: #ffffff !important;
  border-color: #bae6fd !important; /* sky-200 */
}

/* Hover states */
.light-theme [class*="hover:bg-[oklch"]:hover,
.light-theme [class*="hover\\:bg-\\[oklch"]:hover {
  background-color: #e0f2fe !important; /* sky-100 */
}

/* Glass effect replacement for Light Mode */
.light-theme .glass {
  background-color: #ffffff !important;
  border: 1px solid #bae6fd !important; /* sky-200 */
  box-shadow: 0 4px 6px -1px rgba(14, 165, 233, 0.1), 0 2px 4px -1px rgba(14, 165, 233, 0.06) !important;
  backdrop-filter: none !important;
}

/* Inputs and interactive elements */
.light-theme input, 
.light-theme select, 
.light-theme textarea {
  background-color: #e0f2fe !important; /* sky-100 */
  border-color: #7dd3fc !important; /* sky-300 */
  color: #0c4a6e !important;
}

.light-theme input:focus, 
.light-theme select:focus, 
.light-theme textarea:focus {
  background-color: #ffffff !important;
  border-color: #0ea5e9 !important;
}

/* Borders */
.light-theme .border-border,
.light-theme .border-\\[oklch\\(0\\.2_0\\.02_250\\)\\] {
  border-color: #bae6fd !important;
}

/* Specific UI Element Fixes */
.light-theme .shadow-glow,
.light-theme .shadow-glow-yellow {
  box-shadow: 0 10px 15px -3px rgba(14, 165, 233, 0.2), 0 4px 6px -2px rgba(14, 165, 233, 0.1) !important;
}

.light-theme .bg-black\\/20,
.light-theme .bg-black\\/30,
.light-theme .bg-black\\/40,
.light-theme .bg-black\\/50,
.light-theme .bg-black\\/60 {
  background-color: #e0f2fe !important; /* sky-100 */
}

/* Blue & Green Accents */
.light-theme .text-\\[\\#38bdf8\\] { color: #0ea5e9 !important; }
.light-theme .bg-\\[\\#38bdf8\\] { background-color: #0ea5e9 !important; color: #ffffff !important; }
.light-theme .hover\\:text-\\[\\#38bdf8\\]:hover { color: #0284c7 !important; }
.light-theme .hover\\:bg-\\[\\#38bdf8\\]:hover { background-color: #0284c7 !important; }

/* Keep specific text colors intact if they are green/red/yellow */
.light-theme .text-green-400 { color: #16a34a !important; } /* green-600 */
.light-theme .text-red-400, .light-theme .text-\\[\\#f43f5e\\] { color: #e11d48 !important; } /* rose-600 */
.light-theme .text-amber-400 { color: #d97706 !important; } /* amber-600 */

/* Background colors for accents */
.light-theme .bg-green-400 { background-color: #22c55e !important; color: white !important;}
.light-theme .bg-\\[\\#f43f5e\\] { background-color: #f43f5e !important; color: white !important;}

/* Gradients */
.light-theme .bg-gradient-electric {
  background: linear-gradient(135deg, #0ea5e9, #22c55e) !important;
  color: #ffffff !important;
}
.light-theme .text-gradient-electric {
  background: linear-gradient(135deg, #0ea5e9, #22c55e) !important;
  -webkit-background-clip: text !important;
  -webkit-text-fill-color: transparent !important;
}

body {
  transition: background-color 0.4s ease, color 0.4s ease;
}
"""

css_content = re.sub(r'/\* Clean White/Blue/Green Light Mode \*/.*', colorful_light_theme_css, css_content, flags=re.DOTALL)

with open(css_path, 'w', encoding='utf-8') as f:
    f.write(css_content)

print("Colorful Light Theme Applied.")

# --- 2. Mega Translation Dictionary ---
mega_translations = {
    # Core Nav
    'الرئيسية': 'Dashboard',
    'الفواتير والدفع': 'Billing & Payment',
    'التحكم في الأجهزة': 'Device Control',
    'تنبؤات الذكاء الاصطناعي': 'AI Forecasts',
    'سجل المكافآت': 'Rewards History',
    'مقارنة مع الجيران': 'Neighbors Comparison',
    'إدارة الطاقة الشمسية': 'Solar Energy Mgmt',
    'إعدادات الحساب': 'Account Settings',
    'لوحة التحكم': 'Admin Dashboard',
    'التحليلات والمؤشرات': 'Analytics & KPIs',
    'التحصيل والماليات': 'Revenue & Finance',
    'بلاغات التلاعب': 'Fraud Detection',
    'التنبؤ بالأحمال': 'Load Forecasting',
    'التواصل الجماعي': 'Mass Communication',
    'الحالات الطبية': 'Medical Exceptions',
    'تسجيل الخروج': 'Logout',
    
    # Overview / Common
    'استهلاك الشهر': 'Monthly Usage',
    'شريحتك الحالية': 'Current Tier',
    'جيدة': 'Good',
    'الأجهزة الذكية': 'Smart Devices',
    'استهلاك اليوم': 'Today Usage',
    'إنتاج الطاقة الشمسية': 'Solar Production',
    'مرحبا': 'Hello',
    'أهلاً': 'Welcome',
    'جنيه': 'EGP',
    'ج.م': 'EGP',
    'كيلوواط': 'kWh',
    'الاستهلاك': 'Consumption',
    
    # Devices
    'إضافة جهاز جديد': 'Add New Device',
    'اسم الجهاز': 'Device Name',
    'ابحث عن جهازك...': 'Search your device...',
    'غرفة المعيشة': 'Living Room',
    'تكييف الصالة': 'Living Room AC',
    'تلفزيون': 'TV',
    'الصالة': 'Living Room',
    'غرفة النوم': 'Bedroom',
    'تكييف الغرفة': 'Room AC',
    'المطبخ': 'Kitchen',
    'سخان': 'Water Heater',
    'ثلاجة': 'Fridge',
    'إضاءة': 'Lighting',
    'تكييف': 'AC',
    'شغّال': 'ON',
    'متوقف': 'OFF',
    'إغلاق': 'Close',
    'إضافة الجهاز': 'Add Device',
    'مسح': 'Delete',
    'الجدولة الذكية نشطة': 'Smart Scheduling Active',
    'تحكم في أجهزتك لتقليل استهلاكك': 'Control your devices to reduce your consumption',
    'إدارة أجهزتك الذكية ومراقبة استهلاكها': 'Manage your smart devices and monitor consumption',
    
    # Billing
    'دفع الفاتورة الآن': 'Pay Bill Now',
    'دُفعت': 'Paid',
    'استحقاق': 'Due',
    'تصدير تقرير PDF': 'Export PDF Report',
    'فاتورة الشهر': 'Monthly Bill',
    'أبريل': 'April',
    'مارس': 'March',
    'فبراير': 'February',
    'يناير': 'January',
    'السجل الكامل': 'Complete History',
    'تحصيل منزلي': 'Home Collection',
    'محافظ إلكترونية': 'E-Wallets',
    'دفع بالفيزا': 'Pay via Visa',
    'الدفع': 'Payment',
    'طرق الدفع المتاحة': 'Available Payment Methods',
    
    # AI & Solar & Neighbors
    'الذكاء والابتكار': 'Intelligence & Innovation',
    'توقعات ذكية، توأم رقمي، ومحاكاة الأجهزة': 'Smart forecasts, digital twin, and device simulation',
    'توقع فاتورة الشهر': 'Monthly Bill Forecast',
    'وضع التوفير الذكي': 'Smart Saving Mode',
    'محاكي الأجهزة': 'Appliance Simulator',
    'الاستثناءات الطبية': 'Medical Exceptions',
    'الجار الرقمي': 'Digital Neighbor',
    'مقارنة استهلاكك مع جيرانك لتحسين كفاءة الطاقة': 'Compare your consumption with neighbors to improve efficiency',
    'نظام المكافآت': 'Rewards System',
    'حوّل توفيرك إلى مكافآت حقيقية': 'Turn your savings into real rewards',
    'نقاطك الحالية': 'Your Current Points',
    'استبدل النقاط': 'Redeem Points',
    'الطاقة الموفرة': 'Energy Saved',
    'اللوحات تعمل بكفاءة عالية': 'Panels are operating highly efficiently',
    'شبكة': 'Grid',
    
    # Chatbot
    'Nemo المساعد الذكي': 'Nemo AI Assistant',
    'متصل الآن': 'Online',
    'أنا Nemo. اسألني عن استهلاكك، فاتورتك، أو ترشيد الكهرباء.': "I'm Nemo. Ask me about your usage, bills, or saving tips.",
    'اكتب سؤالك هنا...': 'Type your question here...',
    
    # Admin
    'إجمالي المستخدمين': 'Total Users',
    'إجمالي الإيرادات': 'Total Revenue',
    'حالات تلاعب محتملة': 'Potential Fraud Cases',
    'نظرة عامة على النظام': 'System Overview',
    'الخريطة الحرارية للاستهلاك': 'Consumption Heatmap',
    'الأحياء الأعلى استهلاكاً': 'Highest Consumption Areas',
    'أحدث الحركات المالية': 'Recent Transactions',
    'حالات التلاعب': 'Fraud Cases',
    'المنطقة الصناعية': 'Industrial Area',
    'وسط البلد': 'Downtown',
    'تلاعب في العداد': 'Meter Tampering',
    'استهلاك ليلي غير مبرر': 'Unjustified Night Usage',
    'مراجعة': 'Review',
    'رسالة جديدة': 'New Message',
    'الجمهور المستهدف': 'Target Audience',
    'قوالب جاهزة': 'Ready Templates',
    'نص الرسالة': 'Message Body',
    'إرسال الآن': 'Send Now',
    'آخر الحملات': 'Recent Campaigns',
    'المحقق الذكي: استهلاك غير طبيعي': 'Smart Detective: Abnormal Usage',
    'وقت الذروة الآن. يُنصح بتقليل الاستهلاك.': 'Peak time now. It is recommended to reduce consumption.'
}

json_translations = json.dumps(mega_translations, ensure_ascii=False, indent=4)

js_path = 'js/main.js'
with open(js_path, 'r', encoding='utf-8') as f:
    js_content = f.read()

# Replace translations block
js_content = re.sub(r'  const translations = \{.*?\n  \};', f'  const translations = {json_translations};', js_content, flags=re.DOTALL)

with open(js_path, 'w', encoding='utf-8') as f:
    f.write(js_content)

print("Main JS Updated with MEGA Translations.")
