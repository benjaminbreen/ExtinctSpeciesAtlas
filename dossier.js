// Edition links, citations, and old source-panel bookmarks can point inside a closed row.
function revealFragment() {
  let id;
  try {
    id = decodeURIComponent(location.hash.slice(1));
  } catch {
    return;
  }
  const target = document.getElementById(id);
  if (id && !target) return;
  let opened = target?.closest('[data-source-panel]')?.hidden;
  document.dispatchEvent(new CustomEvent('atlas:show-source', { detail: { target } }));
  if (!target) return;
  for (let row = target.closest('details'); row; row = row.parentElement?.closest('details')) {
    if (!row.open) {
      row.open = true;
      opened = true;
    }
  }
  if (opened) {
    const destination = target.matches('.record-details, .record-anchor')
      ? target.closest('[data-source-panel], .record-row') || target : target;
    destination.scrollIntoView({ block: 'start', behavior: 'instant' });
  }
}

window.addEventListener('hashchange', revealFragment);
document.addEventListener('click', event => {
  const anchor = event.target.closest('a[href^="#"]');
  if (anchor?.hash === location.hash) revealFragment();
});
revealFragment();

// The page scan beside the passage follows the selected source.
const scanFigures = [...document.querySelectorAll('[data-scan-for]')];
if (scanFigures.length) {
  document.addEventListener('atlas:source', event => {
    const id = event.detail.panel?.id;
    for (const figure of scanFigures) figure.hidden = figure.dataset.scanFor !== id;
  });
}

