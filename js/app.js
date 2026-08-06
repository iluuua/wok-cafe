// Category filter
const pills = document.querySelectorAll('.pill');
const dishes = document.querySelectorAll('.dish');
pills.forEach(p => p.addEventListener('click', () => {
  pills.forEach(x => {
    x.classList.toggle('is-active', x === p);
    x.setAttribute('aria-pressed', x === p);
  });
  const cat = p.dataset.cat;
  dishes.forEach(d => d.hidden = cat !== 'all' && d.dataset.cat !== cat);
}));

// Mobile nav
const burger = document.getElementById('burger');
const nav = document.getElementById('nav');
burger.addEventListener('click', () => {
  const open = nav.classList.toggle('is-open');
  burger.setAttribute('aria-expanded', open);
});
nav.addEventListener('click', e => {
  if (e.target.tagName === 'A') { nav.classList.remove('is-open'); burger.setAttribute('aria-expanded', 'false'); }
});

// Map on demand
const mapLoad = document.getElementById('mapLoad');
if (mapLoad) mapLoad.addEventListener('click', () => {
  const f = document.createElement('iframe');
  f.src = mapLoad.dataset.src;
  f.title = 'Вок Кафе на карте Волгограда';
  f.allowFullscreen = true;
  mapLoad.replaceWith(f);
}, { once: true });
