function positionPins(sheet, expanded) {
  if (!sheet.clientWidth) return;
  const width = sheet.clientWidth, height = sheet.clientHeight;
  const view = sheet.querySelector('svg').viewBox.baseVal;
  const pins = [...sheet.querySelectorAll('.locator-pin')];
  const positions = [], labels = [];
  for (const pin of pins) {
    const x = Number(pin.dataset.x) * width / view.width;
    const y = Number(pin.dataset.y) * height / view.height;
    const gap = pin.offsetWidth + 2;
    const clamp = (v, max) => Math.max(gap / 2, Math.min(max - gap / 2, v));
    let px = clamp(x, width), py = clamp(y, height);
    // Keep neighboring controls independently tappable. A leader ends at the true coordinate.
    search: for (let radius = 0; radius <= Math.max(width, height); radius += 6) {
      for (let i = 0; i < (radius ? 16 : 1); i++) {
        const angle = i * Math.PI / 8;
        const cx = clamp(x + radius * Math.cos(angle), width);
        const cy = clamp(y + radius * Math.sin(angle), height);
        if (positions.every(p => Math.abs(cx - p.x) >= gap || Math.abs(cy - p.y) >= gap)) {
          px = cx; py = cy;
          break search;
        }
      }
    }
    pin.style.left = (100 * px / width) + '%';
    pin.style.top = (100 * py / height) + '%';
    positions.push({ x: px, y: py, pin });
    const leader = sheet.querySelector('[data-leader="' + CSS.escape(pin.dataset.place) + '"]');
    leader.setAttribute('visibility', Math.hypot(px - x, py - y) > 3 ? 'visible' : 'hidden');
    leader.firstElementChild.setAttribute('x2', px * view.width / width);
    leader.firstElementChild.setAttribute('y2', py * view.height / height);
  }
  if (!expanded) return;
  for (const { x, y, pin } of positions) {
    const label = pin.querySelector('.locator-pin-caption');
    label.hidden = false;
    const w = label.offsetWidth, h = label.offsetHeight;
    const offsets = [[9, -h/2], [-w-9, -h/2], [-w/2, -h-9], [-w/2, 9]];
    const fits = ([dx, dy]) => {
      const l = x + dx, t = y + dy;
      return l >= 2 && l+w <= width-2 && t >= 2 && t+h <= height-2 &&
        positions.every(p => p.pin === pin || p.x+9 < l || p.x-9 > l+w || p.y+9 < t || p.y-9 > t+h) &&
        labels.every(r => l+w+3 < r.l || r.r+3 < l || t+h+2 < r.t || r.b+2 < t);
    };
    const offset = offsets.find(fits);
    if (offset) {
      label.style.transform = 'translate(' + offset[0] + 'px,' + offset[1] + 'px)';
      labels.push({ l:x+offset[0], t:y+offset[1], r:x+offset[0]+w, b:y+offset[1]+h });
    } else label.hidden = true;
  }
}

function mountLocator(map) {
  const resize = map.querySelector('.locator-resize');
  const select = map.querySelector('.locator-regions');
  const sheets = [...map.querySelectorAll('.locator-sheet')];
  const pins = [...map.querySelectorAll('.locator-pin')];
  const popup = map.querySelector('.locator-popover');
  const directory = map.querySelector('.locator-directory');
  const panelPlaces = new Map();
  directory.querySelectorAll('.locator-place').forEach(place => {
    for (const link of place.querySelectorAll('[data-locator-entry]')) {
      const panel = document.getElementById(link.hash.slice(1))?.closest('[data-source-panel]');
      if (!panel) continue;
      if (!panelPlaces.has(panel)) panelPlaces.set(panel, new Set());
      panelPlaces.get(panel).add(place.id);
    }
  });
  // Under a dossier's small map, list only the places named by the selected source.
  // Other pages (the silphium overview) place the map in the hero and have no room for the list.
  const current = map.closest('.dossier-map') ? document.createElement('div') : null;
  if (current) {
    current.className = 'locator-current';
    current.setAttribute('aria-live', 'polite');
    directory.before(current);
  }
  function highlightPlaces(panel) {
    const places = panelPlaces.get(panel);
    pins.forEach(pin => pin.toggleAttribute('data-current-source', Boolean(places?.has('map-place-' + pin.dataset.place))));
    if (!current) return;
    const items = [];
    for (const id of places || []) {
      const place = document.getElementById(id);
      const entries = [...place.querySelectorAll('[data-locator-entry]')]
        .filter(link => document.getElementById(link.hash.slice(1))?.closest('[data-source-panel]') === panel);
      const item = document.createElement('section');
      item.className = 'locator-current-place';
      const name = document.createElement('h3');
      name.textContent = place.querySelector('h3').textContent;
      const precision = place.querySelector('.locator-precision').cloneNode(true);
      item.append(name, precision);
      for (const link of entries) {
        const summary = document.createElement('p');
        summary.className = 'locator-entry-summary';
        summary.textContent = link.querySelector('.locator-entry-summary').textContent;
        item.append(summary);
      }
      items.push(item);
    }
    if (!items.length) {
      const none = document.createElement('p');
      none.className = 'locator-current-none';
      none.textContent = 'No mapped place for this source.';
      items.push(none);
    }
    current.replaceChildren(...items);
  }
  document.addEventListener('atlas:source', event => highlightPlaces(event.detail.panel));
  highlightPlaces(document.querySelector('[data-source-panel]:not([hidden])'));
  let active, pinned = false, dismissTimer;
  const expanded = () => resize.getAttribute('aria-expanded') === 'true';

  function close() {
    clearTimeout(dismissTimer);
    active?.removeAttribute('data-active');
    active?.removeAttribute('aria-describedby');
    if (active?.hasAttribute('data-locator-group')) active.setAttribute('aria-expanded', 'false');
    active = null;
    pinned = false;
    popup.hidden = true;
    popup.replaceChildren();
  }
  function placePopup() {
    if (!active || popup.hidden) return;
    const r = active.getBoundingClientRect(), box = map.getBoundingClientRect();
    // An unpositioned menu can briefly overflow the page and enlarge mobile window.innerWidth.
    const rightEdge = document.documentElement.clientWidth - popup.offsetWidth - 8;
    const left = Math.max(8, Math.min(rightEdge, r.left + r.width/2 - popup.offsetWidth/2));
    const above = r.bottom + popup.offsetHeight + 6 > innerHeight && r.top >= popup.offsetHeight + 6;
    popup.style.left = (left - box.left) + 'px';
    popup.style.top = (above ? r.top - popup.offsetHeight - 3 : r.bottom + 3) - box.top + 'px';
  }
  function show(pin, choose = false) {
    clearTimeout(dismissTimer);
    if (active === pin && pinned === choose) return;
    close();
    active = pin;
    pinned = choose;
    pin.dataset.active = '';
    const place = document.getElementById('map-place-' + pin.dataset.place);
    const group = pin.hasAttribute('data-locator-group');
    const heading = place.querySelector('h3').cloneNode(true);
    const precision = place.querySelector('.locator-precision').cloneNode(true);
    if (group) precision.append(' · ' + place.querySelectorAll('li').length + ' entries');
    popup.append(heading, precision);
    if (choose) {
      pin.setAttribute('aria-expanded', 'true');
      popup.append(place.querySelector('ul').cloneNode(true));
    } else {
      pin.setAttribute('aria-describedby', popup.id);
      const summary = group ? place.dataset.summary : place.querySelector('.locator-entry-summary').textContent;
      if (summary) {
        const text = document.createElement('p');
        text.className = 'locator-entry-summary';
        text.textContent = summary;
        popup.append(text);
      }
    }
    popup.hidden = false;
    placePopup();
  }
  function maybeClose() {
    clearTimeout(dismissTimer);
    if (!pinned) dismissTimer = setTimeout(() => {
      if (!popup.matches(':hover') && !popup.contains(document.activeElement)) close();
    }, 200);
  }
  function refresh() {
    sheets.filter(sheet => !sheet.hidden).forEach(sheet => positionPins(sheet, expanded()));
    placePopup();
  }
  function chooseRegion(region) {
    close();
    sheets.forEach(sheet => { sheet.hidden = sheet.dataset.region !== region; });
    if (select) {
      select.value = region;
      map.querySelector('.locator-head h2').textContent = select.selectedOptions[0].textContent;
    }
    refresh();
  }
  function setSize(large) {
    close();
    resize.setAttribute('aria-expanded', String(large));
    resize.querySelector('.locator-verb').textContent = large ? 'Reduce' : 'Expand';
    map.classList.toggle('locator-expanded', large);
    if (select) select.hidden = !large;
    if (!large) {
      directory.open = false;
      chooseRegion(sheets[0].dataset.region);
    }
    refresh();
    if (map.getBoundingClientRect().top < 0) map.scrollIntoView({ block:'start', behavior:'instant' });
  }
  map.classList.add('locator-ready');
  resize.hidden = false;
  resize.addEventListener('click', () => setSize(!expanded()));
  select?.addEventListener('change', () => chooseRegion(select.value));
  for (const pin of pins) {
    if (pin.hasAttribute('data-locator-group')) {
      pin.setAttribute('aria-expanded','false');
      pin.setAttribute('aria-controls', popup.id);
    }
    pin.addEventListener('pointerenter', e => {
      if (e.pointerType === 'mouse' && !pinned) show(pin);
    });
    pin.addEventListener('pointerleave', maybeClose);
    pin.addEventListener('focus', () => { if (pin !== active || !pinned) show(pin); });
    pin.addEventListener('blur', maybeClose);
  }
  popup.addEventListener('pointerenter', () => clearTimeout(dismissTimer));
  popup.addEventListener('pointerleave', maybeClose);
  // Safari can blur a link on pointerdown before dispatching the click to another link.
  // Dismiss on a new focus destination, while leaving the pending click intact.
  document.addEventListener('focusin', e => {
    if (active && !popup.contains(e.target) && e.target.closest('.locator-pin') !== active) close();
  });
  document.addEventListener('pointerdown', e => {
    if (!popup.contains(e.target) && !e.target.closest('.locator-pin')) close();
  });
  document.addEventListener('keydown', e => {
    if (e.key === 'Escape' && active) {
      e.preventDefault();
      if (popup.contains(document.activeElement)) active.focus({preventScroll:true});
      close();
    }
  });
  map.addEventListener('click', e => {
    if (e.button !== 0 || e.ctrlKey || e.metaKey || e.altKey || e.shiftKey) return;
    const group = e.target.closest('[data-locator-group]');
    if (group) {
      e.preventDefault();
      if (pinned && active === group) { close(); return; }
      show(group, true);
      if (e.detail === 0) popup.querySelector('a').focus({preventScroll:true});
      return;
    }
    const link = e.target.closest('[data-locator-entry]');
    if (link) {
      const target = document.getElementById(decodeURIComponent(link.hash.slice(1)));
      if (!target) return;
      // Preserve native fragment/history navigation, including on a repeated selection.
      document.dispatchEvent(new CustomEvent('atlas:map-target', {detail:{target}}));
      for (let section = target.closest('details'); section; section = section.parentElement?.closest('details')) section.open = true;
      requestAnimationFrame(() => {
        close();
        const destination = target.matches('.record-details, .record-anchor') ? target.closest('[data-source-panel], .record-row') || target : target;
        destination.scrollIntoView({block:'start', behavior:'instant'});
        const focus = target.matches('details') ? target.querySelector('summary') : target;
        if (!focus.hasAttribute('tabindex') && !focus.matches('summary,a,button')) focus.tabIndex = -1;
        focus.focus({preventScroll:true});
      });
      return;
    }
    if (!expanded() && e.target.closest('.locator-sheet')) setSize(true);
  });
  function revealDirectory() {
    const place = map.querySelector('.locator-place:target');
    if (place) {
      setSize(true);
      directory.open = true;
      place.scrollIntoView({block:'start', behavior:'instant'});
    }
  }
  new ResizeObserver(refresh).observe(map);
  window.addEventListener('hashchange', revealDirectory);
  revealDirectory();
  refresh();
}

document.querySelectorAll('.atlas-locator').forEach(mountLocator);
