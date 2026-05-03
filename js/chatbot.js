// chatbot.js - Nemo Chatbot Vanilla JS Implementation

document.addEventListener('DOMContentLoaded', () => {
  // Prevent duplicate injection
  if(document.getElementById('nemoChatbotContainer')) return;

  const username = localStorage.getItem('volt_username') || '';
  
  // Create Container
  const container = document.createElement('div');
  container.id = 'nemoChatbotContainer';
  container.className = 'fixed bottom-6 right-6 z-50';
  
  // Inject HTML
  container.innerHTML = `
    <!-- Chat Window (Hidden by default) -->
    <div id="nemoChatWindow" class="hidden flex-col w-80 sm:w-96 h-[30rem] bg-[oklch(0.12_0.01_250)] border border-border rounded-2xl shadow-glow overflow-hidden mb-4 transition-transform origin-bottom-right">
      
      <!-- Header -->
      <div class="p-4 bg-gradient-electric flex items-center justify-between shadow-md">
        <div class="flex items-center gap-3">
          <div class="w-10 h-10 rounded-full bg-white flex items-center justify-center p-1 shadow-inner">
            <img src="https://api.dicebear.com/7.x/bottts/svg?seed=Nemo&baseColor=38bdf8" alt="Nemo" class="w-full h-full rounded-full" />
          </div>
          <div>
            <h3 class="font-bold text-black" data-i18n="Nemo المساعد الذكي">Nemo المساعد الذكي</h3>
            <p class="text-xs text-black/70 flex items-center gap-1">
              <span class="w-2 h-2 rounded-full bg-green-500 animate-pulse"></span>
              <span data-i18n="متصل الآن">متصل الآن</span>
            </p>
          </div>
        </div>
        <button id="nemoCloseBtn" class="w-8 h-8 rounded-full bg-black/10 hover:bg-black/20 text-black flex items-center justify-center transition">
          <i class="fa-solid fa-xmark"></i>
        </button>
      </div>

      <!-- Messages Area -->
      <div id="nemoMessages" class="flex-1 p-4 overflow-y-auto flex flex-col gap-3 glass">
        <!-- Initial Message -->
        <div class="flex gap-2 w-max max-w-[85%]">
          <div class="w-8 h-8 rounded-full bg-white flex-shrink-0 flex items-center justify-center p-0.5">
            <img src="https://api.dicebear.com/7.x/bottts/svg?seed=Nemo&baseColor=38bdf8" class="w-full h-full rounded-full" />
          </div>
          <div class="p-3 rounded-2xl rounded-tl-none bg-[oklch(0.2_0.02_250)] text-sm border border-border shadow-sm">
            <span data-i18n="أهلاً">أهلاً</span> ${username} 👋 <span data-i18n="أنا Nemo. اسألني عن استهلاكك، فاتورتك، أو ترشيد الكهرباء.">أنا Nemo. اسألني عن استهلاكك، فاتورتك، أو ترشيد الكهرباء.</span>
          </div>
        </div>
      </div>

      <!-- Input Area -->
      <form id="nemoForm" class="p-3 bg-[oklch(0.15_0.02_250)] border-t border-border flex gap-2 items-center">
        <input type="text" id="nemoInput" class="flex-1 bg-[oklch(0.1_0.01_250)] border border-border rounded-xl px-4 py-2 text-sm text-white focus:outline-none focus:border-[#38bdf8] transition-colors" placeholder="اكتب سؤالك هنا..." data-i18n-placeholder="اكتب سؤالك هنا..." autocomplete="off" />
        <button type="submit" class="w-10 h-10 rounded-xl bg-[#38bdf8] text-black hover:bg-[#0284c7] flex items-center justify-center transition flex-shrink-0">
          <i class="fa-solid fa-paper-plane"></i>
        </button>
      </form>
    </div>

    <!-- Toggle Button -->
    <button id="nemoToggleBtn" class="w-14 h-14 rounded-full bg-gradient-electric text-black shadow-glow flex items-center justify-center text-2xl hover:scale-110 transition-transform absolute bottom-0 right-0">
      <i class="fa-solid fa-robot"></i>
    </button>
  `;
  
  document.body.appendChild(container);

  // Logic
  const toggleBtn = document.getElementById('nemoToggleBtn');
  const closeBtn = document.getElementById('nemoCloseBtn');
  const chatWindow = document.getElementById('nemoChatWindow');
  const form = document.getElementById('nemoForm');
  const input = document.getElementById('nemoInput');
  const msgsContainer = document.getElementById('nemoMessages');

  let isOpen = false;

  function toggleChat() {
    isOpen = !isOpen;
    if (isOpen) {
      chatWindow.classList.remove('hidden');
      chatWindow.classList.add('flex');
      toggleBtn.classList.add('hidden'); // Hide the button when open
      setTimeout(() => input.focus(), 100);
    } else {
      chatWindow.classList.add('hidden');
      chatWindow.classList.remove('flex');
      toggleBtn.classList.remove('hidden');
    }
  }

  toggleBtn.addEventListener('click', toggleChat);
  closeBtn.addEventListener('click', toggleChat);

  function addMessage(text, role) {
    const msgDiv = document.createElement('div');
    msgDiv.className = role === 'user' 
      ? 'flex gap-2 w-max max-w-[85%] self-end flex-row-reverse' 
      : 'flex gap-2 w-max max-w-[85%]';
      
    const avatar = role === 'user'
      ? `<div class="w-8 h-8 rounded-full bg-[oklch(0.2_0.02_250)] flex-shrink-0 flex items-center justify-center text-xs border border-border"><i class="fa-solid fa-user"></i></div>`
      : `<div class="w-8 h-8 rounded-full bg-white flex-shrink-0 flex items-center justify-center p-0.5"><img src="https://api.dicebear.com/7.x/bottts/svg?seed=Nemo&baseColor=38bdf8" class="w-full h-full rounded-full" /></div>`;
      
    const bubbleClass = role === 'user'
      ? 'p-3 rounded-2xl rounded-tr-none bg-[#38bdf8] text-black text-sm shadow-sm'
      : 'p-3 rounded-2xl rounded-tl-none bg-[oklch(0.2_0.02_250)] text-sm border border-border shadow-sm';
      
    msgDiv.innerHTML = `
      ${avatar}
      <div class="${bubbleClass}">
        ${text}
      </div>
    `;
    
    msgsContainer.appendChild(msgDiv);
    msgsContainer.scrollTop = msgsContainer.scrollHeight;
  }

  function getReply(text) {
    if (/(فاتور|حساب|ادفع|فلوس|bill|pay)/i.test(text))
      return "بناءً على استهلاكك الحالي، فاتورتك المتوقعة 650 ج.م. تقدر تدفعها من صفحة الفواتير.";
    if (/(شمس|طاقة|لوحات|solar)/i.test(text))
      return "ألواح شمسية 3kW ممكن تغطي 60% من استهلاك شقة عادية وتسترد تكلفتها في 4-5 سنين ☀️.";
    if (/(جار|نيبر|neighbor)/i.test(text))
      return "في صفحة «الجار الرقمي» تقدر تقارن نفسك بجيرانك بشكل مجهول وتشوف ترتيبك 🏆.";
    if (/(مكافآ|نقاط|reward)/i.test(text))
      return "كل ما توفر، تكسب نقاط 🎁 — اصرفها على خصومات في السوق الأخضر.";
    if (/(تكييف|مكيف|ac)/i.test(text))
      return "ظبط التكييف على 24° بيوفر حوالي 20% من فاتورتك مقارنة بـ 20° ❄️.";
    if (/(شكرا|تمام|تسلم|thanks)/i.test(text)) 
      return "في الخدمة دايماً 💚";
    return "ممكن أساعدك في: حساب استهلاكك المثالي، نصائح ترشيد، شرح الفاتورة، الطاقة الشمسية، أو مقارنة الجيران. اسأل براحتك!";
  }

  form.addEventListener('submit', (e) => {
    e.preventDefault();
    const text = input.value.trim();
    if (!text) return;
    
    addMessage(text, 'user');
    input.value = '';
    
    // Simulate delay
    setTimeout(() => {
      const reply = getReply(text);
      addMessage(reply, 'nemo');
    }, 600);
  });
  
  // Ensure the widget respects RTL/LTR
  if(document.documentElement.dir === 'ltr') {
     container.classList.replace('right-6', 'left-6');
     toggleBtn.classList.replace('right-0', 'left-0');
  }

});
