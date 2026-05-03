import glob
import re

# 1. Inject chatbot.js into all HTML files
for filepath in glob.glob('*.html'):
    if filepath == 'index.html':
        continue
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
            
        if 'src="js/chatbot.js"' in content:
            continue
            
        new_content = re.sub(r'(<script src="js/main\.js"></script>)', r'\1\n  <script src="js/chatbot.js"></script>', content)
        
        if new_content != content:
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(new_content)
            print(f"Added chatbot.js to {filepath}")
    except Exception as e:
        print(f"Error {filepath}: {e}")

# 2. Update main.js translation dictionary and logic
js_path = 'js/main.js'
with open(js_path, 'r', encoding='utf-8') as f:
    js_content = f.read()

# I will add the placeholder translation logic inside the applyLanguage function
replacement = """    // Translate Placeholders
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
        // Just restore original Arabic
        newPlace = orig;
      }
      input.setAttribute('placeholder', newPlace);
    });
"""

# Let's just find the `applyLanguage` function and inject this right after the TreeWalker part
# Actually, I can just replace the whole translations object and applyLanguage function

new_translations_block = """  const translations = {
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
    'اكتب سؤالك هنا...': 'Type your question here...'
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
"""

# Apply Regex Replacement
js_content = re.sub(r'  const translations = \{.*?\n  \}\n', new_translations_block, js_content, flags=re.DOTALL)

with open(js_path, 'w', encoding='utf-8') as f:
    f.write(js_content)

print("Main JS Updated")
