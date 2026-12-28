import { TikTokLiveConnection, WebcastEvent } from 'tiktok-live-connector';

const who = (d) => ({ id: d.user?.uniqueId || d.user?.userId || '', name: d.user?.nickname || d.user?.uniqueId || '' });

/** Traduit un événement TikTok vers le format du jeu. Renvoie null s'il faut l'ignorer. */
export function translate(kind, d) {
  switch (kind) {
    case 'chat': return { type: 'comment', ...who(d), text: d.comment || '' };
    case 'gift': {
      const g = d.giftDetails || d.extendedGiftInfo || {};
      // Les cadeaux « combo » (type 1) envoient un message par clic : on ne compte que le dernier.
      if ((g.giftType ?? g.type) === 1 && !d.repeatEnd) return null;
      return { type: 'gift', ...who(d), gift: g.giftName || g.name || `#${d.giftId}`,
        coins: Number(g.diamondCount ?? g.diamond_count ?? 1), count: Math.max(1, Number(d.repeatCount) || 1) };
    }
    case 'like': return { type: 'like', ...who(d), count: Math.max(1, Number(d.likeCount) || 1) };
    case 'follow': return { type: 'follow', ...who(d) };
    case 'share': return { type: 'share', ...who(d) };
    case 'member': return { type: 'join', ...who(d) };
    case 'roomUser': return { type: 'viewers', count: Number(d.viewerCount) || 0 };
    default: return null;
  }
}

/** Cadeaux au fil des clics : chaque clic d'un combo donne tout de suite un événement avec le nombre ajouté et le total. */
export function comboTracker() {
  const seen = new Map();
  return (d) => {
    const g = d.giftDetails || d.extendedGiftInfo || {}, p = who(d), n = Math.max(1, Number(d.repeatCount) || 1), key = `${p.id}|${g.giftName || g.name || d.giftId}|${d.groupId || ''}`;
    let count = n;
    if ((g.giftType ?? g.type) === 1) {
      const prev = seen.get(key) ?? 0; count = d.groupId || n >= prev ? n - prev : n;
      if (d.repeatEnd && !d.groupId) seen.delete(key); else { seen.delete(key); seen.set(key, Math.max(n, d.groupId ? prev : 0)); }
      if (seen.size > 500) seen.delete(seen.keys().next().value);
    }
    return count > 0 ? { type: 'combo', ...p, gift: g.giftName || g.name || `#${d.giftId}`, coins: Number(g.diamondCount ?? g.diamond_count ?? 1), count, total: n } : null;
  };
}

export function connectTikTok({ username, apiKey, emit, status, log = console }) {
  let stopped = false, timer = null, tries = 0, conn = null;
  const kinds = { chat: WebcastEvent.CHAT, gift: WebcastEvent.GIFT, like: WebcastEvent.LIKE,
    follow: WebcastEvent.FOLLOW, share: WebcastEvent.SHARE, member: WebcastEvent.MEMBER, roomUser: WebcastEvent.ROOM_USER };

  const retry = (why) => {
    if (stopped || timer) return;
    const wait = Math.min(60, 8 * 2 ** Math.min(tries++, 3));
    status({ state: 'waiting', detail: why });
    log.warn(`[tiktok] ${why} — nouvel essai dans ${wait} s`);
    timer = setTimeout(() => { timer = null; open(); }, wait * 1000);
  };

  const combo = comboTracker();
  async function open() {
    status({ state: 'connecting' });
    conn = new TikTokLiveConnection(username, { ...(apiKey && { apiKey }), processInitialData: false, enableExtendedGiftInfo: true });
    for (const [kind, name] of Object.entries(kinds)) {
      conn.on(name, (d) => { if (kind === 'gift') { const c = combo(d); if (c) emit(c); } const e = translate(kind, d); if (e) emit(e); });
    }
    conn.on(WebcastEvent.STREAM_END, () => retry('live terminé'));
    conn.on('disconnected', () => retry('déconnecté'));
    conn.on('error', (e) => log.warn('[tiktok]', e?.message || e?.info || e));
    try { await conn.connect(); tries = 0; status({ state: 'live' }); log.info(`[tiktok] connecté au live de @${username}`); }
    catch (e) { retry(e?.message || 'connexion impossible'); }
  }
  open();
  return () => { stopped = true; clearTimeout(timer); conn?.disconnect?.(); };
}
