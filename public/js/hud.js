const $ = (id) => document.getElementById(id);
const icon = {
  devant: '<path d="M12 3c4 0 6 3 6 6s-3 5-6 5-6-2-6-5 2-6 6-6Z" fill="#ff3d6e"/><path d="M12 6c2 0 3 1 3 3s-1 2-3 2-2-3 0-3" fill="none" stroke="#a80f3c" stroke-width="1.6"/><path d="M12 14v8M12 19c3 0 4-1 5-3" stroke="#28b463" stroke-width="2.2" fill="none" stroke-linecap="round"/>',
  pancarte: '<rect x="2" y="5" width="20" height="11" rx="2.5" fill="#a8623a"/><path d="M12 16v6" stroke="#7b4325" stroke-width="3"/><path d="M6 9h12M8 12.500h8" stroke="#ffe9b8" stroke-width="2" stroke-linecap="round"/>',
  colere: '<path d="M8 3c4-2 8 1 8 5 0 3-2 4-1.500 7 .5 4-1.500 7-4 7s-4-3-3.500-7C7.500 11 5 5 8 3Z" fill="#16c5b5"/><path d="M11 6 8 12M11 6l4 6" stroke="#ffd23f" stroke-width="2.400" stroke-linecap="round"/>',
  tatie: '<rect x="5" y="2.500" width="14" height="19" rx="2" fill="#ffd23f"/><path d="m5 2.500 9 3v18l-9-2Z" fill="#12a79d"/><circle cx="11.500" cy="13" r="1.300" fill="#ffe9b8"/>',
};
export class Hud {
  constructor(cfg) {
    $('title').textContent = cfg.titre; $('sub').textContent = cfg.sousTitre; $('goal').style.left = cfg.noteMinimum + '%';
    for (const g of cfg.cadeaux) { const b = document.createElement('button'); b.type = 'button'; b.dataset.action = g.action; b.innerHTML = `<svg viewBox="0 0 24 24" aria-hidden="true">${icon[g.action] ?? icon.devant}</svg><span><b></b><i></i></span>`; b.querySelector('b').textContent = g.texte; b.querySelector('i').textContent = g.exemple; $('gifts').append(b); }
    const tick = () => { $('clock').textContent = new Date().toLocaleTimeString('fr-FR'); }; tick(); setInterval(tick, 1000); this.tagEls = [];
  }
  pop(el, cls = 'pop') { el.classList.remove(cls); void el.offsetWidth; el.classList.add(cls); }
  bubble(b) { const el = $('bubble'); this.gauge(null); if (!b) { el.hidden = true; return; } el.hidden = false; el.className = b.who; $('line').textContent = b.text.replace(/ ([?!:;»])/g, '\u00a0$1'); el.style.setProperty('--fs', b.text.length > 85 ? 5 : b.text.length > 55 ? 5.7 : 6.6); this.pop(el); }
  gauge(v, ok) { const g = $('gauge'); clearInterval(this.gi); if (v === null || v === undefined) { g.hidden = true; return; } g.hidden = false; const bar = $('fill'); if (v === 'think') { g.className = 'think'; $('pts').textContent = '…'; this.gi = setInterval(() => { bar.style.width = 15 + Math.random() * 75 + '%'; }, 190); } else { g.className = ok ? 'ok' : 'no'; bar.style.width = v + '%'; $('pts').textContent = v; } this.last = g; }
  score({ out, in: n }) { for (const [id, v] of [['out', out], ['in', n]]) { const e = $(id); if (e.textContent !== String(v)) { e.textContent = v; this.pop(e.parentElement); } } }
  likes(u) { $('rage').style.width = Math.min(100, u * 100) + '%'; $('ragebox').classList.toggle('hot', u > 0.8); }
  queue(n, name) { $('queue').textContent = n ? `Ensuite : ${name}${n > 1 ? ` +${n - 1}` : ''}` : 'La cour est vide'; }
  stamp(word, score, ok) { const s = $('stamp'); s.hidden = false; s.className = ok ? 'ok' : 'no'; $('sw').textContent = word; $('ss').textContent = `${score}/100`; this.pop(s, 'slam'); clearTimeout(this.st); this.st = setTimeout(() => { s.hidden = true; }, 1700); }
  toast(text, kind) { const t = document.createElement('div'); t.className = kind; t.textContent = text; $('toasts').append(t); while ($('toasts').children.length > 2) $('toasts').firstChild.remove(); setTimeout(() => t.remove(), 4200); }
  banner(text) { const b = $('banner'); b.textContent = text; b.hidden = false; this.pop(b, 'slam'); setTimeout(() => { b.hidden = true; }, 2300); }
  flash(a) { const b = document.querySelector(`#gifts [data-action="${a}"]`); if (b) this.pop(b); }
  hearts(n) { for (let i = 0; i < n && $('hearts').children.length < 24; i++) { const h = document.createElement('i'); h.style.cssText = `left:${70 + Math.random() * 24}%;--x:${(Math.random() - 0.5) * 16}cqw;--c:${['#ff3d5a', '#ffd23f', '#12c2b2', '#ff8a3d'][i % 4]};animation-delay:${i * 90}ms`; h.innerHTML = '<svg viewBox="0 0 24 24"><path fill="currentColor" d="M12 21C3 14 2 10 2 7.500A5 5 0 0 1 12 6a5 5 0 0 1 10 1.500C22 10 21 14 12 21Z"/></svg>'; $('hearts').append(h); setTimeout(() => h.remove(), 2300); } }
  tags(list) { while (this.tagEls.length < list.length) { const e = document.createElement('div'); $('tags').append(e); this.tagEls.push(e); } this.tagEls.forEach((e, i) => { const o = list[i]; e.hidden = !o; if (!o) return; if (e.textContent !== o.name) e.textContent = o.name; e.className = o.big ? 'big' : ''; e.style.left = Math.max(o.big ? 17 : 11, o.x) + '%'; e.style.top = o.y + '%'; }); }
  mode(text, state) { $('mode').textContent = text; $('mode').dataset.s = state; }
}
