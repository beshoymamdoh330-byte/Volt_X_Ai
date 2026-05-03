import os
import re

html_path = 'dashboard_rewards.html'
with open(html_path, 'r', encoding='utf-8') as f:
    content = f.read()

script_replacement = """  <script src="js/db.js"></script>
  <script src="js/main.js"></script>
  <script>
    const sidebar = document.getElementById('sidebar');
    const overlay = document.getElementById('sidebarOverlay');
    
    function toggleSidebar() {
      sidebar.classList.toggle('translate-x-full');
      overlay.classList.toggle('hidden');
    }

    document.addEventListener('DOMContentLoaded', () => {
      const user = window.db.getUser();
      const pointsEl = document.getElementById('userPoints');
      if(pointsEl) pointsEl.innerText = user.points;
    });
  </script>
</body>"""

# We need to give the points element an ID
content = content.replace('<p class="text-5xl font-display font-black">1250 <span', '<p class="text-5xl font-display font-black"><span id="userPoints">1250</span> <span')

content = re.sub(r'<script src="js/db\.js"></script>\n\s*', '', content)
content = re.sub(r'<script src="js/main\.js"></script>\s*<script>.*?</script>\s*</body>', script_replacement, content, flags=re.DOTALL)

with open(html_path, 'w', encoding='utf-8') as f:
    f.write(content)
print("dashboard_rewards updated")
