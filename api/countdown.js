// GET /api/countdown
// Live countdown for the 2027 rate lock emails. Emails embed this URL as an image; each time the
// email is opened, it redirects to the frame for today's date in Dallas:
//   rl-02 .. rl-31  "N days left to lock your rate" (counting today)
//   rl-01           "Last day" (December 31)
//   rl-00           "The rate lock has ended" (January 1 on)
// ?style=gold serves the gold frames (rlg-NN) used by the intro offer emails.
// Frames are rendered by tools/render-ratelock-countdown.sh into emails/img/countdown/.
// The redirect is never cached, so mail apps that respect no-store fetch a fresh frame per open.

const DEADLINE = Date.UTC(2026, 11, 31); // December 31, 2026 (date only)
const MAX = 31;

function todayInDallas(now = new Date()) {
  const [y, m, d] = new Intl.DateTimeFormat('en-CA', { timeZone: 'America/Chicago' })
    .format(now).split('-').map(Number);
  return Date.UTC(y, m - 1, d);
}

module.exports = (req, res) => {
  const days = Math.round((DEADLINE - todayInDallas()) / 86400000) + 1; // Dec 31 = 1
  const n = Math.max(0, Math.min(MAX, days));
  res.setHeader('Cache-Control', 'no-store, no-cache, must-revalidate, max-age=0');
  res.setHeader('Expires', '0');
  res.statusCode = 302;
  const prefix = /[?&]style=gold\b/.test(req.url || '') ? 'rlg' : 'rl';
  res.setHeader('Location', `/emails/img/countdown/${prefix}-${String(n).padStart(2, '0')}.png`);
  res.end();
};
