import Anthropic from '@anthropic-ai/sdk';

/** Appel court à Claude avec réponse JSON. En direct, une réponse tardive ne sert à rien : pas de nouvel essai. */
export function createClaude({ model, client }) {
  const enabled = Boolean(client || process.env.ANTHROPIC_API_KEY || process.env.ANTHROPIC_AUTH_TOKEN || process.env.ANTHROPIC_PROFILE);
  const api = client ?? (enabled ? new Anthropic({ timeout: 9000, maxRetries: 0 }) : null);
  return {
    enabled,
    async ask({ system, content, format, timeout = 9000 }) {
      const params = { model, max_tokens: 2000, system, output_config: { effort: 'low', format }, messages: [{ role: 'user', content }] };
      if (!/haiku/.test(model)) { params.betas = ['server-side-fallback-2026-07-01']; params.fallbacks = 'default'; }
      const res = await api.beta.messages.create(params, { timeout });
      if (res.stop_reason !== 'end_turn') throw new Error(`arrêt : ${res.stop_reason}`);
      return JSON.parse(res.content.filter((b) => b.type === 'text').map((b) => b.text).join(''));
    },
  };
}
