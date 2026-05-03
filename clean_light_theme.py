import re

css_path = 'css/style.css'
with open(css_path, 'r', encoding='utf-8') as f:
    css_content = f.read()

clean_light_theme_css = """/* Clean White/Blue/Green Light Mode */
.light-theme {
  background-color: #f8fafc !important; /* Tailwind slate-50 */
  color: #0f172a !important; /* Tailwind slate-900 */
}

/* Base text colors */
.light-theme .text-white { color: #0f172a !important; }
.light-theme .text-gray-400,
.light-theme .text-gray-500,
.light-theme .text-gray-300 { color: #475569 !important; } /* slate-600 */
.light-theme .text-gray-600 { color: #94a3b8 !important; }

/* Force all OKLCH dark backgrounds to White */
.light-theme [class*="bg-[oklch"],
.light-theme [class*="bg-\\[oklch"] {
  background-color: #ffffff !important;
  border-color: #e2e8f0 !important; /* slate-200 */
}

/* Hover states for dark elements becoming white */
.light-theme [class*="hover:bg-[oklch"]:hover,
.light-theme [class*="hover\\:bg-\\[oklch"]:hover {
  background-color: #f1f5f9 !important; /* slate-100 */
}

/* Glass effect replacement for Light Mode */
.light-theme .glass {
  background-color: #ffffff !important;
  border: 1px solid #e2e8f0 !important;
  box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05), 0 2px 4px -1px rgba(0, 0, 0, 0.03) !important;
  backdrop-filter: none !important;
}

/* Inputs and interactive elements */
.light-theme input, 
.light-theme select, 
.light-theme textarea {
  background-color: #f1f5f9 !important; /* slate-100 */
  border-color: #cbd5e1 !important;
  color: #0f172a !important;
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
  border-color: #e2e8f0 !important;
}

/* Specific UI Element Fixes */
.light-theme .shadow-glow,
.light-theme .shadow-glow-yellow {
  box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.1), 0 4px 6px -2px rgba(0, 0, 0, 0.05) !important;
}

.light-theme .bg-black\\/20,
.light-theme .bg-black\\/30,
.light-theme .bg-black\\/40,
.light-theme .bg-black\\/50,
.light-theme .bg-black\\/60 {
  background-color: #f1f5f9 !important; /* slate-100 */
}

/* Blue & Green Accents (Maintain Vibrancy) */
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

css_content = re.sub(r'/\* Perfect Light Mode via CSS Invert \*/.*', clean_light_theme_css, css_content, flags=re.DOTALL)

with open(css_path, 'w', encoding='utf-8') as f:
    f.write(css_content)

print("Clean Light Theme Applied.")
