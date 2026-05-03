import os
import re

# --- 1. Refine style.css for Light Theme ---
css_path = 'css/style.css'
with open(css_path, 'r', encoding='utf-8') as f:
    css_content = f.read()

# I will replace the existing `.light-theme` with a much more robust one
light_theme_css = """/* Light Mode Overrides */
.light-theme {
  --background: oklch(0.98 0.01 250);
  --foreground: oklch(0.1 0 0);
  --card: oklch(0.95 0.01 250);
  --card-foreground: oklch(0.1 0 0);
  --popover: oklch(0.95 0.01 250);
  --popover-foreground: oklch(0.1 0 0);
  --primary: oklch(0.55 0.15 220); 
  --primary-foreground: oklch(0.98 0.01 250);
  --secondary: oklch(0.9 0.02 250);
  --secondary-foreground: oklch(0.1 0 0);
  --muted: oklch(0.9 0.02 250);
  --muted-foreground: oklch(0.4 0.01 250);
  --accent: oklch(0.65 0.18 90); 
  --accent-foreground: oklch(0.98 0.01 250);
  --border: oklch(0 0 0 / 15%);
  --input: oklch(0 0 0 / 15%);
  --ring: oklch(0.55 0.15 220);

  --gradient-electric: linear-gradient(135deg, oklch(0.55 0.15 220), oklch(0.65 0.18 90));
  --gradient-hero: radial-gradient(ellipse at top, oklch(0.9 0.02 250), oklch(0.98 0.01 250));
  --gradient-card: linear-gradient(145deg, oklch(0.95 0.02 250), oklch(0.98 0.01 250));
  --shadow-glow: 0 0 30px oklch(0.55 0.15 220 / 0.3);
  --shadow-glow-yellow: 0 0 30px oklch(0.65 0.18 90 / 0.3);
}

.light-theme .glass {
  background: oklch(1 1 1 / 0.6);
  backdrop-filter: blur(20px);
  border: 1px solid oklch(0 0 0 / 0.1);
  box-shadow: 0 4px 20px rgba(0,0,0,0.05);
}

/* Force override Tailwind hardcoded colors for Light Mode */
.light-theme .text-white { color: var(--foreground) !important; }
.light-theme .text-gray-300 { color: oklch(0.3 0 0) !important; }
.light-theme .text-gray-400 { color: oklch(0.4 0 0) !important; }
.light-theme .text-gray-500 { color: oklch(0.5 0 0) !important; }
.light-theme .bg-black { background-color: oklch(0.95 0 0) !important; }
.light-theme .bg-black\\/20 { background-color: oklch(0 0 0 / 0.05) !important; }
.light-theme .bg-black\\/30 { background-color: oklch(0 0 0 / 0.08) !important; }
.light-theme .bg-black\\/40 { background-color: oklch(0 0 0 / 0.1) !important; }
.light-theme [class*="bg-\\[oklch\\(0.2_0.02_250\\)"] { background-color: oklch(0.9 0 0) !important; }
.light-theme [class*="bg-\\[oklch\\(0.15_0.02_250\\)"] { background-color: oklch(0.95 0 0) !important; }
.light-theme [class*="bg-\\[oklch\\(0.8_0.15_220\\/0.1\\)"] { background-color: oklch(0.55 0.15 220 / 0.1) !important; }
.light-theme [class*="bg-\\[oklch\\(0.85_0.18_90\\/0.2\\)"] { background-color: oklch(0.65 0.18 90 / 0.15) !important; }

/* Add a transition to body for smooth theme switching */
body {
  transition: background-color 0.4s ease, color 0.4s ease;
}
.glass {
  transition: background-color 0.4s ease, border-color 0.4s ease, box-shadow 0.4s ease, transform 0.2s ease;
}
"""

css_content = re.sub(r'/\* Light Mode Overrides \*/.*', light_theme_css, css_content, flags=re.DOTALL)

with open(css_path, 'w', encoding='utf-8') as f:
    f.write(css_content)

# --- 2. Refine main.js ---
js_path = 'js/main.js'
with open(js_path, 'r', encoding='utf-8') as f:
    js_content = f.read()

# Replace the language and theme toggle sections
theme_lang_replacement = """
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
    'إنتاج الطاقة الشمسية': 'Solar Production'
  };
  
  let currentLang = localStorage.getItem('volt_lang') || 'ar';
  
  function applyLanguage(lang) {
    const isEn = lang === 'en';
    document.documentElement.setAttribute('dir', isEn ? 'ltr' : 'rtl');
    document.documentElement.setAttribute('lang', isEn ? 'en' : 'ar');
    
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
          // Translate AR to EN
          for(const [ar, en] of Object.entries(translations)) {
            if(text === ar) {
               // Store original text
               node.parentElement.setAttribute('data-orig-ar', ar);
               node.nodeValue = node.nodeValue.replace(ar, en);
            }
          }
        } else {
          // Translate EN back to AR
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
"""

js_content = re.sub(r'// --- 2\. Theme Toggle \(Dark/Light\).*', theme_lang_replacement, js_content, flags=re.DOTALL)

with open(js_path, 'w', encoding='utf-8') as f:
    f.write(js_content)

print("CSS and JS refined for Light Theme and Language!")
