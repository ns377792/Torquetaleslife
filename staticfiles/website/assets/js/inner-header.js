'use strict';

// Keep every inner-page header identical to the homepage header.
(async function syncHomepageHeader() {
  const currentHeader = document.querySelector('.page-header');
  if (!currentHeader) return;

  try {
    const response = await fetch('/');
    if (!response.ok) return;
    const html = await response.text();
    const doc = new DOMParser().parseFromString(html, 'text/html');
    const originalTopbar = doc.querySelector('.topbar');
    const originalHeader = doc.querySelector('header[data-header]');
    if (!originalHeader) return;

    const liveTopbar = document.querySelector('.topbar');
    if (originalTopbar && !liveTopbar) {
      currentHeader.before(originalTopbar.cloneNode(true));
    }

    currentHeader.replaceWith(originalHeader.cloneNode(true));
    const header = document.querySelector('header[data-header]');
    const navbar = document.querySelector('[data-navbar]');
    const overlay = document.querySelector('[data-overlay]');
    const togglers = document.querySelectorAll('[data-nav-toggler]');
    const toggle = () => {
      if (!navbar || !overlay) return;
      navbar.classList.toggle('active');
      overlay.classList.toggle('active');
      document.body.classList.toggle('nav-active');
    };
    togglers.forEach((button) => button.addEventListener('click', toggle));
    window.addEventListener('scroll', () => {
      if (!header) return;
      header.classList.toggle('active', window.scrollY >= 50);
    });
  } catch (error) {
    console.warn('Homepage header could not be synchronized.', error);
  }
})();
