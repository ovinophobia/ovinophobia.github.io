// Categories filter the existing Writing list; article addresses stay unchanged.
(() => {
  const grid = document.querySelector('[data-writing-list]');
  if (!grid) return;
  const filters = [...document.querySelectorAll('[data-writing-filter]')];
  const cards = [...grid.querySelectorAll('.section-card-grid > ul > li')];
  const groups = [...grid.querySelectorAll('[data-writing-group]')];
  const categories = new Set(filters.map(link => link.dataset.writingFilter));
  const status = document.querySelector('[data-writing-status]');

  function update() {
    const requested = location.hash.slice(1);
    const selected = categories.has(requested) ? requested : 'all';
    let count = 0;
    for (const card of cards) {
      const category = card.querySelector('[data-writing-category]')?.dataset.writingCategory;
      card.hidden = selected !== 'all' && category !== selected;
      if (!card.hidden) count++;
    }
    for (const group of groups) {
      group.hidden = ![...group.querySelectorAll('.section-card-grid > ul > li')]
        .some(card => !card.hidden);
    }
    for (const link of filters) {
      if (link.dataset.writingFilter === selected) link.setAttribute('aria-current', 'true');
      else link.removeAttribute('aria-current');
    }
    for (const link of document.querySelectorAll('.md-sidebar--primary a[href]')) {
      const url = new URL(link.href);
      if (url.pathname === location.pathname && categories.has(url.hash.slice(1))) {
        link.classList.toggle('md-nav__link--active', url.hash === '#' + selected);
      }
    }
    if (status) status.textContent = `共 ${count} 篇`;
  }
  window.addEventListener('hashchange', update);
  update();
})();
