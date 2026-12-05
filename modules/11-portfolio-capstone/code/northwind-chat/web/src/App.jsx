import { useEffect, useRef, useState } from "react";
import { ask, LimitError, myUsage } from "./api.js";
import { auth } from "./auth.js";

const usd = (x) => `$${x.toFixed(6)}`;

export default function App() {
  const [user, setUser] = useState(null);
  const [ready, setReady] = useState(false);

  useEffect(() => {
    (async () => {
      if (window.location.pathname === "/callback") {
        await auth.signinRedirectCallback();          // swap the code for tokens (PKCE)
        window.history.replaceState({}, "", "/");
      }
      setUser(await auth.getUser());
      setReady(true);
    })();
  }, []);

  if (!ready) return null;
  if (!user || user.expired) return <SignIn />;
  return <Chat user={user} />;
}

function SignIn() {
  return (
    <main className="center">
      <div className="card">
        <div className="logo">Northwind Chat</div>
        <p>Answers from the Northwind help center, with sources.</p>
        <button onClick={() => auth.signinRedirect()}>Sign in</button>
      </div>
    </main>
  );
}

function Chat({ user }) {
  const [messages, setMessages] = useState([]);
  const [question, setQuestion] = useState("");
  const [busy, setBusy] = useState(false);
  const [usage, setUsage] = useState(null);
  const [notice, setNotice] = useState(null);
  const end = useRef(null);

  const refresh = async () => setUsage(await myUsage(user.access_token));
  useEffect(() => { refresh(); }, []);
  useEffect(() => { end.current?.scrollIntoView(); }, [messages]);

  const update = (patch) =>
    setMessages((m) => [...m.slice(0, -1), { ...m[m.length - 1], ...patch(m[m.length - 1]) }]);

  async function send(e) {
    e.preventDefault();
    if (!question.trim() || busy) return;
    const q = question.trim();
    setQuestion(""); setBusy(true); setNotice(null);
    setMessages((m) => [...m, { role: "user", text: q }, { role: "assistant", text: "", sources: [] }]);
    try {
      for await (const { event, data } of ask(q, user.access_token)) {
        if (event === "sources") update(() => ({ sources: data }));
        if (event === "token") update((last) => ({ text: last.text + data }));   // one piece at a time
        if (event === "done") update(() => ({ meta: data }));
        if (event === "error") update(() => ({ text: data, error: true }));
      }
    } catch (err) {
      setMessages((m) => m.slice(0, -1));
      setNotice(err instanceof LimitError
        ? `${err.message}. Resets in ${Math.ceil(err.retryAfter / 3600)} h.`
        : "Could not reach the server.");
    }
    setBusy(false);
    refresh();
  }

  return (
    <main className="app">
      <header>
        <div className="logo">Northwind Chat</div>
        {usage && (
          <div className="usage" data-testid="usage">
            <span className="plan">{usage.plan}</span>
            {usage.requests_used} / {usage.requests_limit} requests today · {usd(usage.cost_today_usd)}
          </div>
        )}
        <div className="who">
          {user.profile.preferred_username}
          <button className="ghost" onClick={() => auth.signoutRedirect()}>Sign out</button>
        </div>
      </header>
      <section className="messages">
        {messages.map((m, i) => (
          <div key={i} className={`msg ${m.role}${m.error ? " error" : ""}`}>
            <div className="text">{m.text || (busy && i === messages.length - 1 ? "…" : "")}</div>
            {m.sources?.length > 0 && <div className="sources">{m.sources.map((s) => <span key={s}>{s}</span>)}</div>}
            {m.meta && (
              <div className="meta">
                {m.meta.first_token_ms == null
                  ? "no model call"
                  : `${m.meta.tokens_in + m.meta.tokens_out} tokens · first token ${(m.meta.first_token_ms / 1000).toFixed(1)} s`}
                {" · "}{usd(m.meta.cost_usd)} · {m.meta.requests_left} left today
              </div>
            )}
          </div>
        ))}
        <div ref={end} />
      </section>
      {notice && <div className="notice" role="alert">{notice}</div>}
      <form onSubmit={send}>
        <input value={question} onChange={(e) => setQuestion(e.target.value)}
               placeholder="Ask about orders, returns, shipping…" maxLength={500} />
        <button disabled={busy}>Send</button>
      </form>
    </main>
  );
}
