// Scientific studies: filter by topic and by year, expand all, and open a study a link points to.
const section = document.getElementById('science');
if (section) {
  const studies = [...section.querySelectorAll('.study')];
  const cards = studies.map(study => study.querySelector('details'));
  const filter = section.querySelector('.science-filter');
  const bars = [...section.querySelectorAll('.science-bar[data-from]')];
  const expand = section.querySelector('.science-expand');
  const status = section.querySelector('.science-status');
  const state = { topic: '', years: null };

  const apply = () => {
    let shown = 0;
    for (const study of studies) {
      const year = Number(study.dataset.year);
      const hide = (state.topic && study.dataset.topic !== state.topic)
        || (state.years && (year < state.years[0] || year > state.years[1]));
      study.hidden = Boolean(hide);
      if (!hide) shown += 1;
    }
    for (const bar of bars) {
      bar.setAttribute('aria-pressed', String(Boolean(state.years) && Number(bar.dataset.from) === state.years[0]));
    }
    section.classList.toggle('has-year', Boolean(state.years));
    if (!status) return;
    if (!state.years) { status.hidden = true; status.textContent = ''; return; }
    const [from, to] = state.years;
    const label = from === to ? String(from) : `${from}–${to}`;
    status.hidden = false;
    status.innerHTML = '';
    status.append(`${shown} of ${studies.length} studies · published ${label} `);
    const clear = document.createElement('button');
    clear.type = 'button';
    clear.textContent = 'Show all years';
    clear.addEventListener('click', () => { state.years = null; apply(); });
    status.append(clear);
  };

  if (filter) {
    filter.hidden = false;
    filter.addEventListener('click', event => {
      const button = event.target.closest('button[data-topic]');
      if (!button) return;
      state.topic = button.dataset.topic;
      for (const other of filter.querySelectorAll('button')) other.setAttribute('aria-pressed', String(other === button));
      apply();
    });
  }

  for (const bar of bars) {
    bar.addEventListener('click', () => {
      const range = [Number(bar.dataset.from), Number(bar.dataset.to)];
      state.years = state.years && state.years[0] === range[0] ? null : range;
      apply();
    });
  }

  if (expand && cards.length > 1) {
    expand.hidden = false;
    const label = () => { expand.textContent = cards.every(card => card.open) ? 'Collapse all' : 'Expand all'; };
    expand.addEventListener('click', () => {
      const open = !cards.every(card => card.open);
      for (const card of cards) card.open = open;
      label();
    });
    for (const card of cards) card.addEventListener('toggle', label);
  }

  // A link to #study-… opens that study, showing it even if a filter had hidden it.
  const reveal = () => {
    const id = decodeURIComponent(location.hash.slice(1));
    if (!id.startsWith('study-')) return;
    const study = document.getElementById(id);
    if (!study || !section.contains(study)) return;
    study.hidden = false;
    study.querySelector('details').open = true;
    study.scrollIntoView({ block: 'start' });
  };
  window.addEventListener('hashchange', reveal);
  document.addEventListener('click', event => {
    const anchor = event.target.closest('a[href^="#study-"]');
    if (anchor && anchor.hash === location.hash) reveal();
  });
  reveal();
}
