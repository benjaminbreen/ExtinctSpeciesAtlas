import './footer.js?v=4';
import { sealMarks } from './assets/species-icons/seal-marks.js';

const species = {
  silphium: '#bd4e36',
  auk: '#536d81',
  seacow: '#68816c',
  dodo: '#856579',
  aurochs: '#8b6743',
  solitaire: '#9a634f',
  saddle: '#58776e',
  domed: '#9a8055',
  bluebuck: '#527d91',
  bluepigeon: '#75638a',
  macaw: '#a35e4b',
  warrah: '#727b56',
  mtortoises: '#7a6658',
  sheldgoose: '#8c7a3e',
  mduck: '#4f7f7a'
};

function setSpecies(name) {
  const item = species[name];
  if (!item) return;
  document.documentElement.style.setProperty('--accent', item);
  const seal = document.querySelector('.seal-symbol');
  if (seal) {
    seal.innerHTML = `<svg viewBox="0 0 100 100" focusable="false" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">${sealMarks[name]}</svg>`;
  }
}

setSpecies(document.body.dataset.species || 'silphium');

if (document.body.dataset.page === 'home') {
  const entries = [...document.querySelectorAll('.species-entry')];
  const params = new URLSearchParams(location.search);
  const tag = params.get('tag');
  const place = params.get('place');
  const labels = JSON.parse(document.getElementById('index-labels')?.textContent || '{}');
  function indexFilter(type, key) {
    if (!key || !entries.some(entry => entry.dataset[type].split(' ').includes(key))) return null;
    return { type, key, label: Object.hasOwn(labels, key) ? labels[key] : key.replaceAll('-', ' ') };
  }
  const selected = indexFilter('tags', tag) || indexFilter('places', place);
  if (selected) {
    const visible = entries.filter(entry => {
      const matches = (entry.dataset[selected.type] || '').split(' ').includes(selected.key);
      entry.hidden = !matches;
      return matches;
    });
    const status = document.querySelector('#filter-status');
    status.hidden = false;
    document.querySelector('#filter-description').textContent = `${selected.type === 'tags' ? 'Subject' : 'Place'}: ${selected.label} · ${visible.length} ${visible.length === 1 ? 'entry' : 'entries'}`;
    document.querySelector('.section-heading span').textContent = `${visible.length} / ${entries.length}`;
  }
  const items = [...document.querySelectorAll('.observe-species')].filter(item => !item.hidden);
  const update = () => {
    const referenceY = window.innerHeight * 0.44;
    const current = items.reduce((best, element) => {
      const rect = element.getBoundingClientRect();
      const distance = rect.top <= referenceY && rect.bottom >= referenceY
        ? 0
        : Math.min(Math.abs(rect.top - referenceY), Math.abs(rect.bottom - referenceY));
      return distance < best.distance ? { element, distance } : best;
    }, { element: items[0], distance: Infinity }).element;
    if (current) setSpecies(current.dataset.species);
    document.body.classList.toggle('has-scrolled', window.scrollY > 150);
  };
  window.addEventListener('scroll', update, { passive: true });
  window.addEventListener('resize', update);
  update();
}

if (['detail', 'source', 'authorities', 'about', 'notes'].includes(document.body.dataset.page)) {
  const updateSeal = () => document.body.classList.toggle('has-scrolled', window.scrollY > 150);
  window.addEventListener('scroll', updateSeal, { passive: true });
  updateSeal();
}

function mountSourceTabs(tablist) {
  const buttons = [...tablist.querySelectorAll('[data-source-tab]')];
  const panels = buttons.map(button => document.getElementById(button.getAttribute('aria-controls')));
  if (!buttons.length || panels.some(panel => !panel)) return;
  const initial = Number(document.body.dataset.defaultSource ?? 0);
  const defaultIndex = panels[initial] ? initial : 0;

  function selectSource(index, focus = false) {
    buttons.forEach((button, i) => {
      const selected = i === index;
      button.setAttribute('aria-selected', String(selected));
      button.tabIndex = selected ? 0 : -1;
    });
    panels.forEach((panel, i) => { panel.hidden = i !== index; });
    if (focus) buttons[index].focus();
    if (tablist.scrollWidth > tablist.clientWidth) {
      const bounds = tablist.getBoundingClientRect();
      const tab = buttons[index].getBoundingClientRect();
      if (tab.left < bounds.left) tablist.scrollLeft += tab.left - bounds.left;
      else if (tab.right > bounds.right) tablist.scrollLeft += tab.right - bounds.right;
    }
    document.dispatchEvent(new CustomEvent('atlas:source', { detail: { index, panel: panels[index] } }));
  }

  function navigate(index, focus = false) {
    const hash = buttons[index].hash;
    if (hash && location.hash !== hash) history.pushState(null, '', hash);
    selectSource(index, focus);
  }

  function showTarget(event) {
    const target = event.detail.target;
    const index = target ? panels.indexOf(target.closest('[data-source-panel]')) : defaultIndex;
    if (index >= 0 && panels[index].hidden) selectSource(index);
  }
  buttons.forEach((button, index) => {
    button.addEventListener('click', event => {
      if (event.button !== 0 || event.ctrlKey || event.metaKey || event.altKey || event.shiftKey) return;
      if (button.hash) event.preventDefault();
      navigate(index);
    });
    button.addEventListener('keydown', event => {
      if (event.key === ' ' && button.hash) {
        event.preventDefault();
        navigate(index);
        return;
      }
      if (!['ArrowUp', 'ArrowDown', 'ArrowLeft', 'ArrowRight', 'Home', 'End'].includes(event.key)) return;
      event.preventDefault();
      const next = event.key === 'Home' ? 0 : event.key === 'End' ? buttons.length - 1
        : (index + (['ArrowDown', 'ArrowRight'].includes(event.key) ? 1 : -1) + buttons.length) % buttons.length;
      navigate(next, true);
    });
  });
  document.addEventListener('atlas:show-source', showTarget);
  document.addEventListener('atlas:map-target', showTarget);
  tablist.setAttribute('data-tabs-ready', '');
  selectSource(defaultIndex);
}

document.querySelectorAll('[role="tablist"]').forEach(mountSourceTabs);
