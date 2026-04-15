// --------------------------------------------------------------
//   AI CHATBOT LOGIC (very lightweight, no external deps)
//   --------------------------------------------------------------
const chatbot = (() => {
  const toggleBtn   = document.getElementById('chatbot-toggle');
  const panel       = document.getElementById('chatbot-panel');
  const closeBtn    = document.getElementById('chatbot-close');
  const form        = document.getElementById('chatbot-form');
  const input       = document.getElementById('chatbot-input');
  const messagesDiv = document.getElementById('chatbot-messages');
  const container   = document.getElementById('chatbot');

  if (!toggleBtn) return; // widget not present on this page

  const responses = {
    "admission": "You can apply online via the Admissions page. Click “Start Application” to begin.",
    "apply": "To apply, visit the Admissions page and click the “Start Application” button.",
    "contact": "You can reach us at info@myschool.edu or call +1 234 567 890.",
    "address": "Our campus is located at 123 School St, City, Country.",
    "hours": "Office hours are Mon–Fri, 8:00 AM – 4:00 PM.",
    "curriculum": "We follow national standards and integrate project‑based learning, STEAM, and language‑immersion programs.",
    "grade": "We serve Kindergarten through High School (ages 3‑18).",
    "default": "I’m sorry, I didn’t understand that. Try asking about admissions, contact info, or curriculum."
  };

  const addMessage = (text, type) => {
    const p = document.createElement('p');
    p.className = type;
    p.textContent = text;
    messagesDiv.appendChild(p);
    messagesDiv.scrollTop = messagesDiv.scrollHeight;
  };

  const getAnswer = (msg) => {
    const lower = msg.toLowerCase();
    for (const key in responses) {
      if (lower.includes(key)) return responses[key];
    }
    return responses["default"];
  };

  const open = () => {
    container.classList.remove('chatbot-closed');
    container.classList.add('chatbot-open');
    toggleBtn.setAttribute('aria-expanded', 'true');
    panel.hidden = false;
    input.focus();
  };
  const close = () => {
    container.classList.remove('chatbot-open');
    container.classList.add('chatbot-closed');
    toggleBtn.setAttribute('aria-expanded', 'false');
    panel.hidden = true;
  };

  // event bindings
  toggleBtn.addEventListener('click', (e) => {
    e.preventDefault();
    open();
  });
  closeBtn.addEventListener('click', close);
  panel.addEventListener('click', (e) => {
    if (e.target === panel) close(); // click outside panel
  });
  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape' && container.classList.contains('chatbot-open')) close();
  });

  form.addEventListener('submit', (e) => {
    e.preventDefault();
    const userMsg = input.value.trim();
    if (!userMsg) return;
    addMessage(userMsg, 'user');
    const answer = getAnswer(userMsg);
    addMessage(answer, 'bot');
    input.value = '';
  });
})();
