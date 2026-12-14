(() => {
  'use strict';
  const key = 'peluangku-saved-v1';
  let saved = new Set();
  try { const value = JSON.parse(localStorage.getItem(key) || '[]'); if (Array.isArray(value)) saved = new Set(value.filter(x => typeof x === 'string' && x.startsWith('/') && !x.startsWith('//')).slice(0, 100)); } catch (_) {}
  const cards = [...document.querySelectorAll('[data-card]')];
  const filters = [...document.querySelectorAll('[data-filter]')];
  const search = document.querySelector('#search');
  let filter = 'all';
  function update() {
    document.querySelectorAll('[data-save]').forEach(b => { const active = saved.has(b.dataset.save); b.hidden = false; b.setAttribute('aria-pressed', String(active)); b.textContent = active ? 'Tersimpan' : 'Simpan'; });
    const count = document.querySelector('#saved-count'); if (count) count.textContent = String(saved.size);
    let visible = 0;
    const query = (search?.value || '').toLocaleLowerCase('id').trim();
    cards.forEach(c => { const category = filter === 'all' || (filter === 'saved' ? saved.has(c.dataset.id) : c.dataset.category === filter); c.hidden = !(category && c.dataset.search.includes(query)); if (!c.hidden) visible++; });
    const label = document.querySelector('#result-count'); if (label) label.textContent = `${visible} panduan ditemukan`;
    const empty = document.querySelector('#empty'); if (empty) empty.hidden = visible !== 0;
    filters.forEach(b => { const active = b.dataset.filter === filter; b.classList.toggle('active', active); b.setAttribute('aria-pressed', String(active)); });
  }
  document.querySelectorAll('[data-save]').forEach(b => b.addEventListener('click', () => { const id = b.dataset.save; if (saved.has(id)) saved.delete(id); else saved.add(id); try { localStorage.setItem(key, JSON.stringify([...saved])); } catch (_) {} update(); }));
  filters.forEach(b => b.addEventListener('click', () => { filter = b.dataset.filter; update(); }));
  search?.addEventListener('input', update);
  document.querySelectorAll('[data-show-saved]').forEach(a => a.addEventListener('click', () => { if (cards.length && search) { filter = 'saved'; search.value = ''; update(); } else { try { sessionStorage.setItem('peluangku-open-saved', '1'); } catch (_) {} } }));
  try { if (cards.length && sessionStorage.getItem('peluangku-open-saved') === '1') { filter = 'saved'; sessionStorage.removeItem('peluangku-open-saved'); } } catch (_) {}
  const tools = document.querySelector('#search-tools'); if (tools) tools.hidden = false;
  update();
})();
