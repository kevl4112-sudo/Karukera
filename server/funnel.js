/** Mesure de l'accroche : parmi les personnes qui arrivent, combien réagissent dans les deux premières minutes ?
 *  Tout reste en mémoire, rien n'est écrit : seuls les totaux sont affichés. */
export function createFunnel({ window = 120, now = () => Date.now() / 1000 } = {}) {
  const seen = new Map(), total = { arrived: 0, comment: 0, gift: 0, first: [] };
  return {
    see(e) {
      if (!e?.id) return; const t = now(), p = seen.get(e.id);
      if (e.type === 'join') { if (!p) { seen.set(e.id, { t }); total.arrived++; } return; }
      const kind = e.type === 'combo' ? 'gift' : e.type; if (!p || !(kind === 'comment' || kind === 'gift') || p[kind] || t - p.t > window) return;
      p[kind] = true; total[kind]++; if (kind === 'comment') total.first.push(t - p.t);
    },
    stats() { const f = [...total.first].sort((a, b) => a - b); return { arrived: total.arrived, comment: total.comment, gift: total.gift, delay: f.length ? Math.round(f[f.length >> 1]) : null }; },
    line() {
      const s = this.stats(), pc = (n) => (s.arrived ? `${n} (${Math.round(n / s.arrived * 100)} %)` : n);
      return `[accroche] ${s.arrived} arrivées · ont commenté en moins de 2 min : ${pc(s.comment)} · ont offert un cadeau : ${pc(s.gift)}${s.delay === null ? '' : ` · premier commentaire après ${s.delay} s (médiane)`}`;
    },
  };
}
