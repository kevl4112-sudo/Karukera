import http from 'node:http';
import { readFile } from 'node:fs/promises';
import { existsSync, readFileSync } from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { WebSocketServer } from 'ws';
import { createBrain } from './brain.js';
import { connectTikTok } from './tiktok.js';
import { isClean, tidy } from '../public/js/moderation.js';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
if (existsSync(path.join(ROOT, '.env'))) process.loadEnvFile(path.join(ROOT, '.env'));

const PORT = Number(process.env.PORT) || 8080;
const USER = (process.env.TIKTOK_USERNAME || '').trim().replace(/^@/, '');
const MODEL = process.env.CLAUDE_MODEL || 'claude-opus-5-6';
const config = JSON.parse(readFileSync(path.join(ROOT, 'public/config.json'), 'utf8'));
const brain = createBrain({ model: MODEL, threshold: config.noteMinimum });

const PUBLIC = path.join(ROOT, 'public');
const THREE = path.join(ROOT, 'node_modules/three');
const TYPES = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.png': 'image/png' };
const CDN = /https:\/\/cdn\.jsdelivr\.net\/npm\/three@[\d.]+\//g;

// L'écoute se fait sur cette machine uniquement ; on refuse aussi les autres sites ouverts dans le navigateur.
const HOSTS = new Set([`localhost:${PORT}`, `127.0.0.1:${PORT}`]);
const allowed = (req) => HOSTS.has(req.headers.host)
  && (!req.headers.origin || HOSTS.has(req.headers.origin.replace(/^http:\/\//, '')));

const server = http.createServer(async (req, res) => {
  const send = (code, body, type = 'application/json') => {
    res.writeHead(code, { 'content-type': `${type}; charset=utf-8`, 'cache-control': 'no-cache' }); res.end(body);
  };
  if (!allowed(req)) return send(403, '{}');
  let url;
  try { url = decodeURIComponent(new URL(req.url, 'http://x').pathname); } catch { return send(400, '{}'); }

  if (req.method === 'POST' && url === '/api/judge') {
    let body = '';
    for await (const c of req) { body += c; if (body.length > 4000) return send(413, '{}'); }
    try {
      const excuse = tidy(JSON.parse(body).excuse, 140);
      if (!excuse || !isClean(excuse)) return send(422, '{"error":"filtré"}');
      return send(200, JSON.stringify(await brain.judge(excuse)));
    } catch { return send(400, '{}'); }
  }

  const base = url.startsWith('/vendor/three/') ? THREE : PUBLIC;
  const rel = base === THREE ? url.slice('/vendor/three/'.length) : url === '/' ? 'index.html' : url.slice(1);
  const file = path.resolve(base, rel);
  if (!file.startsWith(base + path.sep)) return send(404, '{}');
  try {
    let data = await readFile(file);
    // Three.js est servi depuis cette machine : le live ne dépend pas d'un CDN.
    if (file.endsWith('index.html')) data = data.toString().replace(CDN, '/vendor/three/');
    send(200, data, TYPES[path.extname(file)] || 'application/octet-stream');
  } catch { send(404, '{}'); }
});

const wss = new WebSocketServer({ server, path: '/ws', verifyClient: ({ req }) => allowed(req) });
let last = { state: USER ? 'connecting' : 'demo' };
const broadcast = (m) => { const s = JSON.stringify(m); for (const c of wss.clients) if (c.readyState === 1) c.send(s); };
const hello = () => ({ type: 'status', ...last, username: USER, ai: brain.enabled });
wss.on('connection', (ws) => ws.send(JSON.stringify(hello())));

server.listen(PORT, '127.0.0.1', () => {
  console.info(`\n  Mamie Ginette est réveillée.\n  Régie : http://localhost:${PORT}/\n  Écran du live : http://localhost:${PORT}/?live\n`);
  console.info(brain.enabled ? `  Réponses : Claude (${MODEL})` : '  Réponses : intégrées (aucune clé Claude)');
  if (USER) connectTikTok({ username: USER, apiKey: process.env.EULER_API_KEY, emit: broadcast,
    status: (s) => { last = s; broadcast(hello()); } });
  else console.info('  TikTok : mode démo (TIKTOK_USERNAME est vide)');
});
