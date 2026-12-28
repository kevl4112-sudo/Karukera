const $ = (id) => document.getElementById(id);
const icon = {
  tarte: '<path d="M2.500 13h19l-2.500 7h-14Z" fill="#d98a45"/><path d="M6 13.500 7 20M12 13.500V20M18 13.500 17 20" stroke="#a8602a" stroke-width="1.200"/><path d="M2 13c0-3 2.500-4 4-4 .5-3 3-4.500 5-4 1-2.500 3-2 3 0 3 0 4 2 4 4 2 0 4 1.500 4 4Z" fill="#fff8ea"/><circle cx="13" cy="3.600" r="2" fill="#ff3d5a"/>',
  emmenage: '<path d="M12 2.500 22 11h-3v10H5V11H2Z" fill="#ffd23f"/><rect x="9.500" y="13" width="5" height="8" rx="1" fill="#12a79d"/><path d="M12 2.500 22 11h-3l-7-6-7 6H2Z" fill="#ff6b4a"/>',
  immunite: '<path d="M12 2.500 20.500 5.500v6c0 5-3.500 8.500-8.500 10.500-5-2-8.500-5.500-8.500-10.500v-6Z" fill="#12c2b2"/><path d="m8 12 3 3 5.500-6" fill="none" stroke="#fff" stroke-width="2.400" stroke-linecap="round" stroke-linejoin="round"/>',
  fete: '<circle cx="12" cy="13.500" r="7.500" fill="#ff7ab8"/><path d="M12 1.500V6M5 11.500h14M5 16h14M9.500 6.500c-2 4-2 10 0 14M14.500 6.500c2 4 2 10 0 14" stroke="#fff" stroke-width="1.200" fill="none"/><path d="M3 4l1 2M20.500 3.500l-1 2" stroke="#ffd23f" stroke-width="2" stroke-linecap="round"/>',
  devant: '<path d="M12 3c4 0 6 3 6 6s-3 5-6 5-6-2-6-5 2-6 6-6Z" fill="#ff3d6e"/><path d="M12 6c2 0 3 1 3 3s-1 2-3 2-2-3 0-3" fill="none" stroke="#a80f3c" stroke-width="1.6"/><path d="M12 14v8M12 19c3 0 4-1 5-3" stroke="#28b463" stroke-width="2.2" fill="none" stroke-linecap="round"/>',
  pancarte: '<rect x="1.5" y="5" width="21" height="14" rx="2" fill="#0f6b43"/><rect x="3.2" y="6.7" width="17.600" height="10.600" rx="1" fill="#1550b0" stroke="#fff"/><path d="M9 10h6M6 14h12" stroke="#fff" stroke-width="1.800" stroke-linecap="round"/>',
  colere: '<path d="M2 17c0-5 3-9 7-9 3 0 4 3 7 4s6 2 6 5v1.500H2Z" fill="#c8303c"/><path d="M2 17c0-5 3-9 7-9l2 1c-2 4-5 5-9 8Z" fill="#fdf1e4"/><path d="M13 11v7M17 13v5M10 15h11" stroke="#17233f" stroke-width="1.200"/><rect x="1.500" y="17.500" width="21" height="2.500" rx="1.200" fill="#7b4a2c"/>',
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
  queue(n, name) { $('queue').textContent = n ? `Ensuite : ${name}${n > 1 ? ` +${n - 1}` : ''}` : 'Personne dans la rue'; }
  stamp(word, score, ok) { const s = $('stamp'); s.hidden = false; s.className = ok ? 'ok' : 'no'; $('sw').textContent = word; $('ss').textContent = `${score}/100`; this.pop(s, 'slam'); clearTimeout(this.st); this.st = setTimeout(() => { s.hidden = true; }, 1700); }
  toast(text, kind) { const t = document.createElement('div'); t.className = kind; t.textContent = text; $('toasts').append(t); while ($('toasts').children.length > 2) $('toasts').firstChild.remove(); setTimeout(() => t.remove(), 4200); }
  banner(text) { const b = $('banner'); b.textContent = text; b.hidden = false; this.pop(b, 'slam'); setTimeout(() => { b.hidden = true; }, 2300); }
  flash(a) { const b = document.querySelector(`#gifts [data-action="${a}"]`); if (b) this.pop(b); }
  hearts(n) { for (let i = 0; i < n && $('hearts').children.length < 24; i++) { const h = document.createElement('i'); h.style.cssText = `left:${70 + Math.random() * 24}%;--x:${(Math.random() - 0.5) * 16}cqw;--c:${['#ff3d5a', '#ffd23f', '#12c2b2', '#ff8a3d'][i % 4]};animation-delay:${i * 90}ms`; h.innerHTML = '<svg viewBox="0 0 24 24"><path fill="currentColor" d="M12 21C3 14 2 10 2 7.500A5 5 0 0 1 12 6a5 5 0 0 1 10 1.500C22 10 21 14 12 21Z"/></svg>'; $('hearts').append(h); setTimeout(() => h.remove(), 2300); } }
  tags(list) { while (this.tagEls.length < list.length) { const e = document.createElement('div'); $('tags').append(e); this.tagEls.push(e); } this.tagEls.forEach((e, i) => { const o = list[i]; e.hidden = !o; if (!o) return; if (e.textContent !== o.name) e.textContent = o.name; e.className = `${o.big ? 'big' : ''} ${o.cls ?? ''}`; e.style.left = Math.max(o.big ? 17 : 11, o.x) + '%'; e.style.top = o.y + '%'; }); }
  mode(text, state) { $('mode').textContent = text; $('mode').dataset.s = state; }
}
