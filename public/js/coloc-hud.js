import { Hud } from './hud.js';
const $ = (id) => document.getElementById(id), set = (e, t) => { if (e.textContent !== t) e.textContent = t; };
export class ColocHud extends Hud {
  constructor(cfg) { super(cfg); this.names = []; this.cta(null); const place = () => { const s = $('stage'); this.wire = s.clientHeight ? ($('low').offsetTop - s.clientWidth * 0.062) / s.clientHeight : 0.7; }; place(); setInterval(place, 700); }
  bubble(b) { super.bubble(b); $('headline').classList.toggle('under', Boolean(b)); }
  house(n, max) { const e = $('in'), v = `${n}/${max}`; if (e.textContent !== v) { e.textContent = v; this.pop(e.parentElement); } }
  timer(s) { const e = $('out'), v = s > 0 ? `${Math.floor(s / 60)}:${String(Math.floor(s % 60)).padStart(2, '0')}` : 'VOTE'; if (e.textContent !== v) { e.textContent = v; e.parentElement.classList.toggle('hurry', s < 20); } }
  queue(n, name) { $('queue').textContent = n ? `Emménage : ${name}${n > 1 ? ` +${n - 1}` : ''}` : 'Écris « je suis… » pour emménager'; }
  headline(t) { const e = $('headline'); e.hidden = !t; if (!t) return; e.textContent = t; this.pop(e); }
  /** La seule chose à faire maintenant, toujours au même endroit. */
  cta(q) { const e = $('sub'), t = q ? `${q} Tape 1 ou 2`.replace(/ ([?!])/g, '\u00a0$1') : 'Écris ton pire défaut : « je suis… »'; if (e.textContent !== t) { e.textContent = t; e.classList.toggle('go', Boolean(q)); this.pop(e); } }
  stamp(word, small, ok) { super.stamp(word, '', ok); $('ss').textContent = small; }
  /** Grand mot-choc avec le pseudo de la personne ; les répétitions se cumulent. */
  shout(name, what) { const now = performance.now(); this.combo = this.shouted === name + what && now - this.shoutAt < 2600 ? this.combo + 1 : 1; this.shouted = name + what; this.shoutAt = now; const e = $('shout'); e.hidden = false; $('sn').textContent = this.combo > 1 ? `${name} ×${this.combo}` : name; $('sd').textContent = what; this.pop(e, 'slam'); clearTimeout(this.sh); this.sh = setTimeout(() => { e.hidden = true; }, 1900); }
  perch(list) {
    while (this.names.length < list.length) { const e = document.createElement('div'); e.append(document.createElement('b'), document.createElement('span')); $('perch').append(e); this.names.push(e); }
    this.names.forEach((e, i) => { const o = list[i]; e.hidden = !o; if (!o) return; const [b, s] = e.children; set(b, o.name); s.hidden = !o.text; if (o.text) { set(s, o.text); s.style.setProperty('--sx', `${Math.max(-50, Math.min(50, (50 - o.x) * 0.9)) - 50}%`); } e.className = o.cls; e.style.left = `${o.x}%`; e.style.top = `${o.y}%`; });
  }
  vote(v) {
    const e = $('vote'); e.hidden = !v; if (!v) return; const sum = v.n[0] + v.n[1]; set($('q'), v.q.replace(/ ([?!])/g, '\u00a0$1'));
    v.names.forEach((n, i) => { const r = e.querySelectorAll('.cand')[i]; r.querySelector('b').textContent = n; r.querySelector('i').style.width = `${sum ? v.n[i] / sum * 100 : 50}%`; r.querySelector('em').textContent = v.n[i]; }); $('left').textContent = `${v.left} s`;
  }
}
