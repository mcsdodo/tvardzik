const $ = (sel, el = document) => el.querySelector(sel);
const $$ = (sel, el = document) => [...el.querySelectorAll(sel)];

/* Mobile menu */
$('.burger')?.addEventListener('click', e => {
  const open = document.documentElement.classList.toggle('open');
  e.currentTarget.setAttribute('aria-expanded', open);
});

/* Back to top */
const up = $('.to-top');
if (up) {
  const toggle = () => up.classList.toggle('show', scrollY > 200);
  addEventListener('scroll', toggle, { passive: true });
  up.onclick = () => scrollTo({ top: 0, behavior: 'smooth' });
  toggle();
}

/* Photo grid: each photo goes to the shortest column */
function layout(grid) {
  const cols = innerWidth > 768 ? +grid.dataset.cols : 2;
  const total = grid.clientWidth, gap = total * grid.dataset.gutter / 2000;
  const raw = (total - gap * (cols - 1)) / cols, w = Math.ceil(raw);
  const heights = Array(cols).fill(0);
  for (const fig of grid.children) {
    const img = $('img', fig), h = Math.ceil(raw * img.getAttribute('height') / img.getAttribute('width'));
    const c = heights.indexOf(Math.min(...heights));
    fig.style.cssText = `left:${Math.round(c * (raw + gap))}px;top:${Math.round(heights[c])}px;width:${w}px;height:${h}px`;
    heights[c] += h + gap;
  }
  grid.style.height = Math.max(...heights) - gap + 'px';
  grid.classList.add('ready');
}
const grids = $$('.masonry');
const relayout = () => grids.forEach(layout);
relayout();
addEventListener('resize', relayout);

/* Lightbox */
const links = $$('.masonry a, a.zoom');
if (links.length) {
  const box = document.createElement('dialog');
  box.className = 'lightbox';
  box.innerHTML = `<img alt=""><button class="x" aria-label="Zavrieť"><svg viewBox="0 0 20 20"><path d="M2 2l16 16M18 2L2 18"/></svg></button>
    <button class="l" aria-label="Predchádzajúca"><svg viewBox="0 0 20 20"><path d="M13 1L7 10l6 9"/></svg></button>
    <button class="r" aria-label="Ďalšia"><svg viewBox="0 0 20 20"><path d="M7 1l6 9-6 9"/></svg></button>`;
  document.body.append(box);
  let i = 0;
  const show = n => { i = (n + links.length) % links.length; $('img', box).src = links[i].href; };
  links.forEach((a, n) => a.addEventListener('click', e => { e.preventDefault(); show(n); box.showModal(); }));
  box.addEventListener('click', e => {
    if (e.target.closest('.l')) show(i - 1);
    else if (e.target.closest('.r')) show(i + 1);
    else if (e.target.closest('.x') || e.target === box) box.close();
  });
  box.addEventListener('keydown', e => {
    if (e.key === 'ArrowLeft') show(i - 1);
    if (e.key === 'ArrowRight') show(i + 1);
  });
}

/* Reviews carousel, endless in both directions */
$$('.reviews').forEach(rev => {
  const list = $('.carousel ul', rev), arrows = $$('.arrows button', rev);
  const step = () => list.children[1].offsetLeft - list.children[0].offsetLeft;
  const slide = (from, to) => list.animate(
    [{ transform: `translateX(${from}px)` }, { transform: `translateX(${to}px)` }], { duration: 500, easing: 'ease' });
  const next = () => { const s = step(); list.append(list.firstElementChild); slide(s, 0); };
  const prev = () => { const s = step(); list.prepend(list.lastElementChild); slide(-s, 0); };
  arrows[0].onclick = prev;
  arrows[1].onclick = next;
  let x = 0;
  list.addEventListener('touchstart', e => { x = e.touches[0].clientX; }, { passive: true });
  list.addEventListener('touchend', e => {
    const d = e.changedTouches[0].clientX - x;
    if (Math.abs(d) > 50) (d < 0 ? next : prev)();
  });
  const place = () => arrows.forEach(b => { b.style.top = list.offsetTop + list.offsetHeight / 2 + 'px'; });
  place();
  new ResizeObserver(place).observe(list);
});

/* Video: the Vimeo player loads only after a click */
$$('.video').forEach(v => v.addEventListener('click', () => {
  v.classList.add('on');
  v.innerHTML = `<iframe src="https://player.vimeo.com/video/${v.dataset.vimeo}?autoplay=1&dnt=1" allow="autoplay; fullscreen; picture-in-picture" title="Video"></iframe>`;
}, { once: true }));

/* Parts that the demo does not include */
const NOTES = {
  album: 'Ukážka obsahuje jeden album: Lívia a Dano.',
  form: 'Ukážka: formulár sa neodoslal. Napíšte na info@vladotvardzik.sk.',
  lock: 'Ukážka: súkromné galérie klientov nie sú súčasťou dema.',
};
function toast(text) {
  $('.toast')?.remove();
  const t = document.createElement('div');
  t.className = 'toast';
  t.role = 'status';
  t.textContent = text;
  document.body.append(t);
  setTimeout(() => t.remove(), 5000);
}
$$('[data-demo]').forEach(el => el.addEventListener(el.matches('form') ? 'submit' : 'click', e => {
  e.preventDefault();
  toast(NOTES[el.dataset.demo]);
}));

/* Tiles of albums that the demo does not include open the sample album */
if (location.hash === '#ukazka') toast(NOTES.album);

/* Fade in on scroll */
const seen = new IntersectionObserver(entries => entries.forEach(e => {
  if (e.isIntersecting) { e.target.classList.add('in'); seen.unobserve(e.target); }
}));
$$('.b:not(.card) > *, figure, .albums a, .clients li').forEach(el => { el.classList.add('fade'); seen.observe(el); });
