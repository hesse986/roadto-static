/* „Na tej stronie" (D-S93-06): na stronach z co najmniej 3 rozwijanymi sekcjami pokazuje
   na górze treści klikalne skróty do sekcji. Klik otwiera sekcję i przewija do niej.
   Bez nowych treści — tytuły brane z istniejących sekcji. */
(function () {
  var col = document.querySelector('main .content__col');
  if (!col) return;
  var items = Array.prototype.slice.call(col.querySelectorAll('details.chapter'));
  if (items.length < 3) return;
  var box = document.createElement('nav');
  box.className = 'skrot';
  box.setAttribute('aria-label', 'Na tej stronie');
  var h = document.createElement('p');
  h.className = 'skrot__h';
  h.textContent = 'Na tej stronie';
  box.appendChild(h);
  var list = document.createElement('div');
  list.className = 'skrot__list';
  items.forEach(function (d, i) {
    var t = d.querySelector('.chapter__title');
    if (!t) return;
    if (!d.id) d.id = 'sekcja-' + (i + 1);
    var a = document.createElement('a');
    a.href = '#' + d.id;
    a.textContent = t.textContent.trim();
    a.addEventListener('click', function (e) {
      e.preventDefault();
      d.open = true;
      d.scrollIntoView({ behavior: 'smooth', block: 'start' });
      if (history.replaceState) history.replaceState(null, '', '#' + d.id);
    });
    list.appendChild(a);
  });
  box.appendChild(list);
  var lead = col.querySelector('.lead-block, .ex-lead');
  if (lead && lead.nextSibling) col.insertBefore(box, lead.nextSibling);
  else col.insertBefore(box, col.firstChild);
  if (location.hash) {
    var target = document.getElementById(location.hash.slice(1));
    if (target && target.tagName === 'DETAILS') target.open = true;
  }
})();
