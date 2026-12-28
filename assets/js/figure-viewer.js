(() => {
  const viewer = document.querySelector('#viewer');
  if (!viewer.showModal) return;

  const canvas = viewer.querySelector('.canvas');
  const image = canvas.querySelector('img');
  const original = viewer.querySelector('a');
  const buttons = viewer.querySelectorAll('[data-zoom]');
  let level = 0;

  function resize(next) {
    const x = (canvas.scrollLeft + canvas.clientWidth / 2) / canvas.scrollWidth;
    const y = (canvas.scrollTop + canvas.clientHeight / 2) / canvas.scrollHeight;
    level = next;
    const fit = Math.min(canvas.clientWidth, canvas.clientHeight * image.naturalWidth / image.naturalHeight);
    image.style.width = Math.floor(fit * 1.5 ** level) + 'px';
    canvas.scrollLeft = x * canvas.scrollWidth - canvas.clientWidth / 2;
    canvas.scrollTop = y * canvas.scrollHeight - canvas.clientHeight / 2;
    buttons[0].disabled = level === 0;
    buttons[2].disabled = level === 5;
  }

  for (const button of buttons) {
    const delta = Number(button.dataset.zoom);
    button.onclick = () => resize(delta ? level + delta : 0);
  }
  viewer.onclick = event => {
    if (event.target === viewer) viewer.close();
  };
  window.addEventListener('resize', () => {
    if (viewer.open && image.naturalWidth) resize(level);
  });
  image.onload = () => resize(0);
  viewer.onclose = () => image.removeAttribute('src');

  for (const thumbnail of document.querySelectorAll('section a > img')) {
    const link = thumbnail.parentElement;
    if (!/\.(png|jpe?g|webp|svg)$/i.test(link.pathname)) continue;
    link.setAttribute('aria-haspopup', 'dialog');
    link.title = 'Enlarge figure';
    link.addEventListener('click', event => {
      if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey || event.button) return;
      event.preventDefault();
      original.href = link.href;
      image.alt = thumbnail.alt;
      image.src = link.href;
      viewer.showModal();
    });
  }
})();
