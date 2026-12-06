// Inline crops: the cited lines of each scan, drawn beside the edited text.
{
  const source = document.getElementById('line-reader-data');
  const records = source ? JSON.parse(source.textContent) : {};
  const margin = [.022, .018];
  for (const link of document.querySelectorAll('[data-line-crop]')) {
    const record = records[link.dataset.lineId];
    const stage = link.querySelector('.line-crop-stage');
    if (!record || !stage) continue;
    const page = record.pages[0];
    const regions = page.regions;
    const left = Math.max(0, Math.min(...regions.map(r => r[0])) - margin[0]);
    const top = Math.max(0, Math.min(...regions.map(r => r[1])) - margin[1]);
    const width = Math.min(1, Math.max(...regions.map(r => r[0] + r[2])) + margin[0]) - left;
    const height = Math.min(1, Math.max(...regions.map(r => r[1] + r[3])) + margin[1]) - top;
    const frame = document.createElement('span');
    frame.className = 'line-crop-frame';
    const scan = new Image();
    scan.alt = 'Cited lines in the scan of ' + page.label;
    scan.decoding = 'async';
    scan.loading = 'lazy';
    Object.assign(scan.style, {
      width: (100 / width) + '%', height: (100 / height) + '%',
      left: (-100 * left / width) + '%', top: (-100 * top / height) + '%'
    });
    // A printed page is roughly 2:3; the loaded scan replaces this estimate.
    frame.style.aspectRatio = (2 * width) + ' / ' + (3 * height);
    frame.append(scan);
    for (const [x, y, w, h] of regions) {
      const mark = document.createElement('span');
      mark.className = 'line-crop-mark';
      Object.assign(mark.style, {
        left: (100 * (x - left) / width) + '%', top: (100 * (y - top) / height) + '%',
        width: (100 * w / width) + '%', height: (100 * h / height) + '%'
      });
      frame.append(mark);
    }
    scan.onload = () => {
      frame.style.aspectRatio = (scan.naturalWidth * width) + ' / ' + (scan.naturalHeight * height);
      link.classList.add('line-crop-ready');
    };
    scan.onerror = () => link.classList.add('line-crop-failed');
    stage.replaceChildren(frame);
    scan.src = page.src;
  }
}

const dialog = document.getElementById('line-reader-dialog');
const data = document.getElementById('line-reader-data');
if (dialog && data && typeof dialog.showModal === 'function') {
  const records = JSON.parse(data.textContent);
  let trigger;
  let activeId;
  let selectedPage;
  let wholePage;
  let revealOnClose = false;
  let renderVersion = 0;

  dialog.innerHTML = `
    <header class="line-reader-header">
      <h2 id="line-reader-title"></h2>
      <button class="line-reader-close" type="button" aria-label="Close passage viewer">Close <span aria-hidden="true">×</span></button>
    </header>
    <div class="line-reader-content">
      <div class="line-reader-controls">
        <div class="line-reader-mode" role="group" aria-label="Facsimile view">
          <button type="button" data-line-mode="crop">Cited lines</button>
          <button type="button" data-line-mode="page">Whole page</button>
        </div>
        <div class="line-reader-pages" role="group" aria-label="Pages containing this passage"></div>
      </div>
      <figure class="line-reader-figure">
        <div class="line-reader-stage" tabindex="0" role="region" aria-label="Facsimile of the cited lines"></div>
        <p class="line-reader-pan" hidden>Scroll sideways to read the scan.</p>
        <figcaption class="line-reader-caption"><span class="line-reader-page-label"></span><a class="line-reader-archive" target="_blank" rel="noopener noreferrer">Open archive page <span aria-hidden="true">↗</span></a></figcaption>
      </figure>
      <blockquote class="line-reader-quote"></blockquote>
      <div class="line-reader-translation" hidden><p lang="en"></p><small></small></div>
      <span class="line-reader-status" role="status"></span>
    </div>`;

  const title = dialog.querySelector('h2');
  const close = dialog.querySelector('.line-reader-close');
  const stage = dialog.querySelector('.line-reader-stage');
  const panHelp = dialog.querySelector('.line-reader-pan');
  const pageLabel = dialog.querySelector('.line-reader-page-label');
  const archive = dialog.querySelector('.line-reader-archive');
  const quote = dialog.querySelector('blockquote');
  const translation = dialog.querySelector('.line-reader-translation');
  const pageChoices = dialog.querySelector('.line-reader-pages');
  const modes = [...dialog.querySelectorAll('[data-line-mode]')];
  const status = dialog.querySelector('.line-reader-status');

  function updatePanHelp() {
    panHelp.hidden = stage.scrollWidth <= stage.clientWidth + 2;
  }
  new ResizeObserver(updatePanHelp).observe(stage);

  function cropBox(regions) {
    const marginX = .022;
    const marginY = .018;
    const left = Math.max(0, Math.min(...regions.map(r => r[0])) - marginX);
    const top = Math.max(0, Math.min(...regions.map(r => r[1])) - marginY);
    const right = Math.min(1, Math.max(...regions.map(r => r[0] + r[2])) + marginX);
    const bottom = Math.min(1, Math.max(...regions.map(r => r[1] + r[3])) + marginY);
    return [left, top, right - left, bottom - top];
  }

  function showPage() {
    const version = ++renderVersion;
    const page = records[activeId].pages[selectedPage];
    const regions = page.regions;
    const [left, top, width, height] = wholePage ? [0, 0, 1, 1] : cropBox(regions);
    const description = wholePage ? 'Whole page with the cited lines marked' : 'Facsimile of the cited lines';
    stage.setAttribute('aria-label', description);
    stage.setAttribute('aria-busy', 'true');
    stage.classList.toggle('line-reader-whole', wholePage);
    pageLabel.textContent = page.label;
    archive.href = page.url;
    modes.forEach(button => button.setAttribute('aria-pressed', String((button.dataset.lineMode === 'page') === wholePage)));
    [...pageChoices.children].forEach((button, i) => button.setAttribute('aria-pressed', String(i === selectedPage)));

    const frame = document.createElement('div');
    frame.className = 'line-reader-frame';
    const scan = new Image();
    scan.className = 'line-reader-scan';
    scan.alt = page.label + '. ' + description + '.';
    scan.style.width = (100 / width) + '%';
    scan.style.height = (100 / height) + '%';
    scan.style.left = (-100 * left / width) + '%';
    scan.style.top = (-100 * top / height) + '%';
    frame.append(scan);

    for (const [x, y, w, h] of regions) {
      const mark = document.createElement('span');
      mark.className = 'line-reader-mark';
      mark.setAttribute('aria-hidden', 'true');
      mark.style.left = (100 * (x - left) / width) + '%';
      mark.style.top = (100 * (y - top) / height) + '%';
      mark.style.width = (100 * w / width) + '%';
      mark.style.height = (100 * h / height) + '%';
      frame.append(mark);
    }

    scan.onload = () => {
      if (version !== renderVersion) return;
      frame.style.aspectRatio = (scan.naturalWidth * width) + ' / ' + (scan.naturalHeight * height);
      if (!wholePage) {
        // Keep narrow screens close to the printed type size. The crop can pan horizontally.
        frame.style.minWidth = Math.min(scan.naturalWidth, 950) * width + 'px';
      }
      stage.replaceChildren(frame);
      const firstWord = (regions[0][0] - left) / width * frame.clientWidth;
      stage.scrollLeft = wholePage ? 0 : Math.max(0, firstWord - 12);
      updatePanHelp();
      stage.removeAttribute('aria-busy');
      status.textContent = page.label + '. ' + description + '.';
    };
    scan.onerror = () => {
      if (version !== renderVersion) return;
      const message = document.createElement('p');
      message.textContent = 'The scan could not be loaded. The digitized page is available in the archive.';
      stage.replaceChildren(message);
      panHelp.hidden = true;
      stage.removeAttribute('aria-busy');
      status.textContent = message.textContent;
    };
    stage.replaceChildren();
    panHelp.hidden = true;
    scan.src = page.src;
  }

  function openRecord(id) {
    if (activeId === id && dialog.open) return;
    const record = records[id];
    activeId = id;
    selectedPage = 0;
    wholePage = false;
    title.textContent = record.title;
    quote.textContent = record.quote;
    quote.lang = record.lang || document.documentElement.lang;
    translation.hidden = !(record.translation || record.translation_credit);
    translation.querySelector('p').textContent = record.translation || '';
    translation.querySelector('p').hidden = !record.translation;
    translation.querySelector('small').textContent = record.translation_credit || '';
    translation.querySelector('small').hidden = !record.translation_credit;
    pageChoices.replaceChildren();
    pageChoices.hidden = record.pages.length < 2;
    record.pages.forEach((page, index) => {
      const choice = document.createElement('button');
      choice.type = 'button';
      choice.textContent = page.shortLabel || page.label.match(/\bp\.\s*[0-9ivxlcdm]+\b/i)?.[0] || String(index + 1);
      choice.setAttribute('aria-label', page.label);
      choice.addEventListener('click', () => { selectedPage = index; showPage(); });
      pageChoices.append(choice);
    });
    if (!dialog.open) dialog.showModal();
    dialog.scrollTop = 0;
    close.focus({ preventScroll: true });
    showPage();
  }

  function idFromHash() {
    const id = new URLSearchParams(location.hash.slice(1)).get('line');
    return Object.hasOwn(records, id) ? id : null;
  }

  function syncLocation() {
    const id = idFromHash();
    if (id) {
      if (!trigger || trigger.dataset.lineId !== id) {
        const candidates = [...document.querySelectorAll('.line-reader-trigger')].filter(link => link.dataset.lineId === id);
        trigger = candidates.find(link => link.getClientRects().length) || candidates[0];
      }
      if (trigger) document.dispatchEvent(new CustomEvent('atlas:show-source', { detail: { target: trigger } }));
      openRecord(id);
    } else if (dialog.open) {
      dismissViewer();
    }
  }

  function closeRecord() {
    if (history.state?.atlasLineReader === activeId) {
      history.back();
    } else {
      const target = trigger?.closest('[id]') || document.getElementById('passage') || document.getElementById('record');
      history.replaceState(history.state, '', target ? '#' + encodeURIComponent(target.id) : location.pathname + location.search);
      revealOnClose = true;
      dismissViewer();
    }
  }

  for (const link of document.querySelectorAll('.line-reader-trigger')) {
    const id = link.dataset.lineId;
    if (!Object.hasOwn(records, id)) continue;
    link.setAttribute('aria-haspopup', 'dialog');
    link.addEventListener('click', event => {
      if (event.button !== 0 || event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
      event.preventDefault();
      trigger = link;
      history.pushState({ ...history.state, atlasLineReader: id }, '', '#line=' + encodeURIComponent(id));
      openRecord(id);
    });
  }
  modes.forEach(button => button.addEventListener('click', () => {
    wholePage = button.dataset.lineMode === 'page';
    showPage();
  }));
  close.addEventListener('click', closeRecord);
  dialog.addEventListener('cancel', event => { event.preventDefault(); closeRecord(); });
  dialog.addEventListener('click', event => {
    if (event.target !== dialog) return;
    const r = dialog.getBoundingClientRect();
    if (event.clientX < r.left || event.clientX > r.right || event.clientY < r.top || event.clientY > r.bottom) closeRecord();
  });
  function dismissViewer() {
    // Restore focus now. The native close event can arrive after the next keyboard action.
    dialog.close();
    ++renderVersion;
    activeId = null;
    if (trigger) {
      if (revealOnClose) {
        for (let item = trigger.parentElement; item; item = item.parentElement) {
          if (item instanceof HTMLDetailsElement) item.open = true;
        }
        trigger.scrollIntoView({ block: 'center', behavior: 'instant' });
      }
      trigger.focus({ preventScroll: true });
    }
    revealOnClose = false;
  }
  window.addEventListener('hashchange', syncLocation);
  window.addEventListener('popstate', syncLocation);
  syncLocation();
}
