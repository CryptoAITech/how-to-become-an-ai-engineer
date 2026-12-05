import { readEvents } from "./sse.js";

const API = import.meta.env.VITE_API_URL;

export class LimitError extends Error {
  constructor(message, retryAfter) {
    super(message);
    this.retryAfter = Number(retryAfter);
  }
}

export async function* ask(question, token) {
  const r = await fetch(`${API}/chat`, {
    method: "POST",
    headers: { Authorization: `Bearer ${token}`, "Content-Type": "application/json" },
    body: JSON.stringify({ question }),
  });
  if (r.status === 429) throw new LimitError((await r.json()).detail, r.headers.get("Retry-After"));
  if (!r.ok) throw new Error(`HTTP ${r.status}`);
  yield* readEvents(r.body);
}

export async function myUsage(token) {
  const r = await fetch(`${API}/me/usage`, { headers: { Authorization: `Bearer ${token}` } });
  return r.ok ? r.json() : null;
}
