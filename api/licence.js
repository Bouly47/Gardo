// Relay for the Lemon Squeezy licence API (used only if the browser blocks the direct call).
// Runs as a Vercel function at /api/licence. It holds no secret: the licence key is sent by the user.
module.exports = async (req, res) => {
  const action = String((req.query && req.query.action) || '');
  if (req.method !== 'POST' || !['activate', 'validate', 'deactivate'].includes(action)) {
    res.status(400).json({error: 'Bad request'}); return;
  }
  const raw = typeof req.body === 'string' ? req.body : new URLSearchParams(req.body || {}).toString();
  const allowed = new URLSearchParams();
  for (const [k, v] of new URLSearchParams(raw)) if (['license_key', 'instance_name', 'instance_id'].includes(k)) allowed.set(k, v.slice(0, 200));
  try {
    const r = await fetch('https://api.lemonsqueezy.com/v1/licenses/' + action, {
      method: 'POST', headers: {'Accept': 'application/json', 'Content-Type': 'application/x-www-form-urlencoded'}, body: allowed.toString()
    });
    res.status(r.status).setHeader('Content-Type', 'application/json');
    res.send(await r.text());
  } catch (e) {
    res.status(502).json({error: 'Lemon Squeezy unreachable'});
  }
};
