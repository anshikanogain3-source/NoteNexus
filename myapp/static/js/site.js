function showToast(message, icon = '✅') {
  let toast = document.getElementById('__toast');
  if (!toast) {
    toast = document.createElement('div');
    toast.id = '__toast';
    toast.className = 'toast';
    document.body.appendChild(toast);
  }

  toast.innerHTML = `<span class="toast-icon">${icon}</span><span>${message}</span>`;
  toast.classList.add('show');
  clearTimeout(toast._timeout);
  toast._timeout = setTimeout(() => toast.classList.remove('show'), 3000);
}

function initRevealAnimations() {
  const revealElements = document.querySelectorAll('.reveal');
  if (!revealElements.length) return;

  const observer = new IntersectionObserver((entries) => {
    entries.forEach((entry) => {
      if (entry.isIntersecting) {
        entry.target.classList.add('visible');
      }
    });
  }, { threshold: 0.12 });

  revealElements.forEach((element) => observer.observe(element));
}

function initBackToTopButton() {
  const button = document.getElementById('back-to-top');
  if (!button) return;

  const toggleButton = () => {
    const offset = window.pageYOffset || document.documentElement.scrollTop;
    if (offset > 400) {
      button.classList.add('show');
    } else {
      button.classList.remove('show');
    }
  };

  button.addEventListener('click', () => {
    window.scrollTo({ top: 0, behavior: 'smooth' });
  });

  window.addEventListener('scroll', toggleButton);
  toggleButton();
}

function initPlaceholderActions() {
  document.body.addEventListener('click', (event) => {
    const target = event.target.closest('button, a');
    if (!target) return;

    if (target.tagName === 'A' && target.getAttribute('href') === '#') {
      event.preventDefault();
      showToast('Feature coming soon', '✨');
      return;
    }

    if (target.tagName === 'BUTTON') {
      const type = target.getAttribute('type');
      const isSubmit = type === 'submit';
      const isButton = type === 'button' || !type;
      if (isButton && (target.classList.contains('btn-sm') || target.classList.contains('btn-icon') || target.classList.contains('btn-submit'))) {
        event.preventDefault();
        showToast('This action is not wired yet', '✨');
      }
    }
  });
}

function initGlobalSiteScripts() {
  initRevealAnimations();
  initBackToTopButton();
  initPlaceholderActions();
}

document.addEventListener('DOMContentLoaded', initGlobalSiteScripts);
