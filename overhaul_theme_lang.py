import os
import re
import glob

# --- TASK 1: Perfect Light Mode ---
css_path = 'css/style.css'
with open(css_path, 'r', encoding='utf-8') as f:
    css_content = f.read()

light_theme_css = """/* Perfect Light Mode via CSS Invert */
.light-theme {
  filter: invert(1) hue-rotate(180deg) brightness(1.05) contrast(0.95);
  background-color: oklch(0.12 0.01 250); /* Force dark base so it inverts to light */
}

/* Prevent double inversion for media and accents */
.light-theme img,
.light-theme canvas,
.light-theme video,
.light-theme .revert-invert,
.light-theme .theme-toggle-btn i,
.light-theme button[title="Language"] span,
.light-theme .fa-robot {
  filter: invert(1) hue-rotate(180deg);
}

body {
  transition: background-color 0.4s ease, filter 0.4s ease;
}
"""

css_content = re.sub(r'/\* Light Mode Overrides \*/.*', light_theme_css, css_content, flags=re.DOTALL)

with open(css_path, 'w', encoding='utf-8') as f:
    f.write(css_content)

print("CSS Light Theme Overhauled.")

# --- TASK 2: Full Site Translation ---
# I will supply a large mapping dictionary that covers almost the entire site.
comprehensive_translations = {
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
    
    'استهلاك الشهر': 'Monthly Usage',
    'شريحتك الحالية': 'Current Tier',
    'جيدة': 'Good',
    'الأجهزة الذكية': 'Smart Devices',
    'استهلاك اليوم': 'Today Usage',
    'إنتاج الطاقة الشمسية': 'Solar Production',
    'Nemo المساعد الذكي': 'Nemo AI Assistant',
    'متصل الآن': 'Online',
    'أهلاً': 'Hello',
    'أنا Nemo. اسألني عن استهلاكك، فاتورتك، أو ترشيد الكهرباء.': "I'm Nemo. Ask me about your usage, bills, or saving tips.",
    'اكتب سؤالك هنا...': 'Type your question here...',
    
    'إجمالي المستخدمين': 'Total Users',
    'إجمالي الإيرادات': 'Total Revenue',
    'الطاقة الموفرة': 'Energy Saved',
    'حالات تلاعب محتملة': 'Potential Fraud Cases',
    'نظرة عامة على النظام': 'System Overview',
    'الخريطة الحرارية للاستهلاك': 'Consumption Heatmap',
    'الأحياء الأعلى استهلاكاً': 'Highest Consumption Areas',
    'أحدث الحركات المالية': 'Recent Transactions',
    'دُفعت': 'Paid',
    'استحقاق': 'Due',
    'تصدير تقرير PDF': 'Export PDF Report',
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
    'أبريل': 'April',
    'مارس': 'March',
    'فبراير': 'February',
    'يناير': 'January',
    'السجل الكامل': 'Complete History',
    'تحصيل منزلي': 'Home Collection',
    'محافظ إلكترونية': 'E-Wallets',
    'دفع بالفيزا': 'Pay via Visa',
    'دفع الفاتورة الآن': 'Pay Bill Now',
    'فاتورة الشهر': 'Monthly Bill',
    'المحقق الذكي: استهلاك غير طبيعي': 'Smart Detective: Abnormal Usage',
    'وقت الذروة الآن. يُنصح بتقليل الاستهلاك.': 'Peak time now. It is recommended to reduce consumption.',
    'تفعيل وضع السفر': 'Activate Vacation Mode',
    'تحكم في أجهزتك لتقليل استهلاكك': 'Control your devices to reduce your consumption',
    'مقارنة الساعات': 'Hourly Comparison',
    'اللوحات تعمل بكفاءة عالية': 'Panels are operating highly efficiently',
    'إضافة جهاز جديد': 'Add New Device',
    'إدارة أجهزتك الذكية ومراقبة استهلاكها': 'Manage your smart devices and monitor consumption',
    'استهلاك حالي': 'Current Usage',
    'شبكة': 'Grid',
    'خريطة المكان': 'Place Map',
    'الجدولة الذكية نشطة': 'Smart Scheduling Active',
    'تكييف الصالة': 'Living Room AC',
    'الصالة': 'Living Room',
    'تلفزيون': 'TV',
    'غرفة المعيشة': 'Living Room',
    'تكييف الغرفة': 'Room AC',
    'غرفة النوم': 'Bedroom',
    'الاستهلاك': 'Consumption',
    'الذكاء والابتكار': 'Intelligence & Innovation',
    'توقعات ذكية، توأم رقمي، ومحاكاة الأجهزة': 'Smart forecasts, digital twin, and device simulation',
    'توقع فاتورة الشهر': 'Monthly Bill Forecast',
    'وضع التوفير الذكي': 'Smart Saving Mode',
    'محاكي الأجهزة': 'Appliance Simulator',
    'الاستثناءات الطبية': 'Medical Exceptions',
    'رفع طلب جديد': 'Submit New Request',
    'الجار الرقمي': 'Digital Neighbor',
    'مقارنة استهلاكك مع جيرانك لتحسين كفاءة الطاقة': 'Compare your consumption with neighbors to improve efficiency',
    'نظام المكافآت': 'Rewards System',
    'حوّل توفيرك إلى مكافآت حقيقية': 'Turn your savings into real rewards',
    'نقاطك الحالية': 'Your Current Points',
    'استبدل النقاط': 'Redeem Points'
}

import json
json_translations = json.dumps(comprehensive_translations, ensure_ascii=False, indent=4)

js_path = 'js/main.js'
with open(js_path, 'r', encoding='utf-8') as f:
    js_content = f.read()

# Replace translations block
js_content = re.sub(r'  const translations = \{.*?\n  \};', f'  const translations = {json_translations};', js_content, flags=re.DOTALL)

with open(js_path, 'w', encoding='utf-8') as f:
    f.write(js_content)

print("Main JS Updated with Comprehensive Translations.")
