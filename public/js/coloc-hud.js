import { Hud } from './hud.js';
const $ = (id) => document.getElementById(id);
export class ColocHud extends Hud {
  bubble(b) { super.bubble(b); $('headline').classList.toggle('under', Boolean(b)); }
  house(day, n, max) { for (const [id, v] of [['out', day], ['in', `${n}/${max}`]]) { const e = $(id); if (e.textContent !== String(v)) { e.textContent = v; this.pop(e.parentElement); } } }
  queue(n, name) { $('queue').textContent = n ? `Emménage : ${name}${n > 1 ? ` +${n - 1}` : ''}` : 'Chambre à louer'; }
  headline(t) { const e = $('headline'); e.hidden = !t; if (!t) return; e.textContent = t; this.pop(e); }
  stamp(word, small, ok) { super.stamp(word, '', ok); $('ss').textContent = small; }
  vote(v) {
    const e = $('vote'); e.hidden = !v; if (!v) return; const sum = v.n[0] + v.n[1];
    v.names.forEach((n, i) => { const r = e.querySelectorAll('.cand')[i]; r.querySelector('b').textContent = n; r.querySelector('i').style.width = `${sum ? v.n[i] / sum * 100 : 50}%`; r.querySelector('em').textContent = v.n[i]; }); $('left').textContent = `${v.left} s`;
  }
}
