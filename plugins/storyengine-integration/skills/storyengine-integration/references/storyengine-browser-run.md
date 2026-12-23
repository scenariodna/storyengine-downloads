# Running a StoryEngine Sandbox pass in the browser

Shared by StoryEngine Integration (clients) and StoryEngine Workshop (students). Keep the two copies identical.

Use these scripts for every automatic pass, whether it sends a full prompt or answers an assistant's menu by label. They replace natural-language page searches (the sidebar lists every past chat and floods the result), form fills, screenshots and spaced length checks. A pass is about six tool calls: load the browser tools in one search, get the tab context, open the assistant, send, wait (again only if not done), and read the reply once as page text.

## Open the assistant

Open the assistant's own page from the gateway (https://storyengine.scenariodna.com/), matching it by its visible name. Never invent a deep link. Reuse the conversation the pass belongs to when one is open; otherwise the send script starts a new chat with Begin chat.

## Send

Send the prompt text only: no code-fence label (such as `ts` or `text`) and no leading or trailing backticks. Paste the approved text between the backticks; escape any backtick or `${` in it. The script reports "signed out" when the StoryEngine sign-in cookie shows no session (a signed-out assistant page renders blank), clicks Begin chat when it is there, waits for the new chat page (which can swap its message box a moment after it opens), and waits until StoryEngine has taken the message (a new user message, the message box cleared, or a reply starting). It clicks Submit once: if nothing confirms within ten seconds it reports "prompt not confirmed" instead of clicking again, so a slow page can never cause a second send. It never sends twice: when the last message in the conversation is already this prompt, it sends nothing and reports "already sent", so a retry after a timeout cannot duplicate the pass.

```js
await (async () => {
  const PROMPT = `PASTE THE APPROVED PROMPT HERE`;
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  // Wait up to 10 seconds for the page to finish loading (a message box or a Begin chat button).
  for (let i = 0; i < 40 && !document.querySelector('textarea') && ![...document.querySelectorAll('button')].some(b => /^\s*begin( chat)?\s*$/i.test(b.textContent || '')); i++) await sleep(250);
  if (document.querySelector('input[type=password]')) return { ok: false, step: 'sign-in page' };
  if (/(^|; )__client_uat=0(;|$)/.test(document.cookie)) return { ok: false, step: 'signed out' };
  const begin = [...document.querySelectorAll('button')].find(b => /^\s*begin( chat)?\s*$/i.test(b.textContent || b.getAttribute('aria-label') || ''));
  if (begin) begin.click();
  for (let i = 0; i < 40 && !location.pathname.includes('/chat/'); i++) await sleep(250);
  await sleep(1500);
  for (let i = 0; i < 40 && /Generating response|Composing answer/i.test(document.querySelector('[role=log]')?.innerText || ''); i++) await sleep(500);
  const isMenuOnly = () => { const l = document.querySelector('[role=log]'); const u = l ? [...l.querySelectorAll('.is-user')] : []; return u.length > 0 && u.every(e => /^\s*menu\s*$/i.test(e.innerText)); };
  // Let a new chat settle: the message box is there and the conversation has stopped changing for 3 seconds.
  // Some StoryEngine versions also send "menu" by themselves; if one appears, wait for its answer so it is not read as the reply to the prompt.
  const counts = () => { const l = document.querySelector('[role=log]'); return l ? l.querySelectorAll('.is-user').length + ':' + l.querySelectorAll('.is-assistant').length : 'none'; };
  let prev = counts(), still = 0;
  for (let i = 0; i < 40 && still < 6; i++) { await sleep(500); const c = counts(); still = (c === prev && document.querySelector('textarea')) ? still + 1 : 0; prev = c; }
  if (!document.querySelector('textarea')) return { ok: false, step: 'session not ready' };
  if (isMenuOnly()) {
    const done = () => { const a = [...(document.querySelector('[role=log]')?.querySelectorAll('.is-assistant') || [])].pop(); return a && [...a.querySelectorAll('button')].some(b => /copy|retry/i.test(b.textContent + (b.getAttribute('aria-label') || ''))) && !/Generating response|Composing answer/i.test(document.querySelector('[role=log]')?.innerText || ''); };
    for (let i = 0; i < 120 && !done(); i++) await sleep(500);
    if (!done()) return { ok: false, step: 'assistant not responding' };
    await sleep(1000);
  }
  const log = () => document.querySelector('[role=log]');
  const users = () => log()?.querySelectorAll('.is-user').length || 0;
  const norm = t => (t || '').replace(/\s+/g, ' ').trim();
  const lastUser = [...(log()?.querySelectorAll('.is-user') || [])].pop();
  if (lastUser && norm(lastUser.innerText) === norm(PROMPT)) {
    const after = [...(log()?.querySelectorAll('.is-user,.is-assistant') || [])].slice(-1)[0];
    window.__seRun = { assistants0: (log()?.querySelectorAll('.is-assistant').length || 0) - (after && after.classList.contains('is-assistant') ? 1 : 0) };
    return { ok: true, sent: false, step: 'already sent; wait for or read the reply instead' };
  }
  const users0 = users();
  window.__seRun = { assistants0: document.querySelector('[role=log]')?.querySelectorAll('.is-assistant').length || 0 };
  for (let attempt = 1; attempt <= 3; attempt++) {
    const ta = document.querySelector('textarea');
    if (!ta) { await sleep(1500); continue; }
    Object.getOwnPropertyDescriptor(HTMLTextAreaElement.prototype, 'value').set.call(ta, PROMPT);
    ta.dispatchEvent(new Event('input', { bubbles: true }));
    await sleep(400);
    document.querySelector('button[aria-label="Submit"]')?.click();
    // Confirm by any sign that StoryEngine took the message: a new user message, the box cleared, or a reply starting.
    const took = () => users() > users0 || !(document.querySelector('textarea')?.value || '').trim() || /Generating response|Composing answer/i.test(log()?.innerText || '') || (log()?.querySelectorAll('.is-assistant').length || 0) > window.__seRun.assistants0;
    for (let i = 0; i < 40; i++) { await sleep(250); if (took()) return { ok: true, sent: true, attempt }; }
    return { ok: false, step: 'prompt not confirmed in the conversation' };
  }
  return { ok: false, step: 'prompt not confirmed in the conversation' };
})()
```

## Wait

Checks inside the page every 2 seconds for up to 40 seconds and returns `done: true` once the newest reply has stopped growing and shows its Copy or Retry controls. When it returns `done: false`, run it again. A long prompt or a busy assistant can take three minutes or more: keep running the wait script, up to five times in all. After each wait that is not done, write one short line in the chat so the person sees progress, for example "StoryEngine is still writing (about 2,400 characters so far)." or "StoryEngine has not started its reply yet." Nothing else between waits.

**Never reload, navigate away from or close the StoryEngine tab while a reply is generating.** StoryEngine saves a new conversation only when its first reply finishes: a reload mid-reply loses the prompt and the reply, leaves an empty chat with no title, and costs a whole extra pass (seen in a live run on 12 December 2026). Read the page with the page-text tool only; it does not reload. Never resend while a reply is generating or before the conversation has been read.

```js
await (async () => {
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  const run = window.__seRun || { assistants0: 0 };
  const end = Date.now() + 40000;
  let last = -1, same = 0;
  while (Date.now() < end) {
    const l = document.querySelector('[role=log]');
    const msgs = l ? l.querySelectorAll('.is-assistant') : [];
    const busy = l && /Generating response|Composing answer/i.test(l.innerText);
    if (msgs.length > run.assistants0 && !busy) {
      const m = msgs[msgs.length - 1];
      const len = m.innerText.length;
      const controls = [...m.querySelectorAll('button')].some(b => /copy|retry/i.test(b.textContent + (b.getAttribute('aria-label') || '')));
      same = (len === last && controls) ? same + 1 : 0;
      last = len;
      if (same >= 2) return { done: true, chars: len };
    }
    await sleep(2000);
  }
  const l2 = document.querySelector('[role=log]');
  const m2 = l2 ? [...l2.querySelectorAll('.is-assistant')] : [];
  const writing = m2.length > run.assistants0 ? m2[m2.length - 1].innerText.length : 0;
  const busy2 = l2 && /Generating response|Composing answer/i.test(l2.innerText);
  return { done: false, chars: writing, writing: writing > 0, busy: !!busy2, signedOut: /(^|; )__client_uat=0(;|$)/.test(document.cookie) };
})()
```

## Read

Read the reply once with the page-text tool. Leave the tab open.

## When a script reports a problem

- **signed out** or **sign-in page:** open the gateway in the same browser and ask the person to sign in themselves, then try again. The desktop app's built-in browser keeps its own sign-ins, separate from Chrome, so a first run there usually needs this once. When the built-in browser's pane is hidden, ask the person to bring it back in the Claude desktop app (Cmd+Shift+B on Mac, Ctrl+Shift+B on Windows) first. Never type a password or code.
- **session not ready:** the new chat never showed its message box within 20 seconds, so the page has not reached StoryEngine yet (often a sign-in that needs refreshing after the tab sat idle). Nothing was sent, so reloading is safe here: reload the assistant page once and run the send script again. If it reports this a second time, check sign-in (open https://storyengine.scenariodna.com/ and ask the person to sign out and back in themselves), then try once more.
- **assistant not responding:** a new chat sends "menu" by itself, and the assistant did not answer it within a minute. The prompt was not sent. Tell the person StoryEngine is not responding right now, keep the prompt, and offer to try again in a few minutes or the manual path. Do not open more chats.
- **already sent:** run the wait script, then read. Do not send again.
- **still generating after eight waits, or no reply yet:** leave the tab as it is. Tell the person StoryEngine is still working in their StoryEngine tab and that the chat gets a title in the sidebar once the reply is saved, and offer to read it when they say "read it". Do not reload, resend or offer a shortened prompt: a slow reply is not a failed one.
- **empty chat after a reload:** the pass was lost before it was saved. Send once into a new chat (open the assistant's page and let the send script click Begin chat), not into the empty one.
- **prompt not confirmed:** read the conversation with the page-text tool before anything else (without telling the person about this step). If the prompt is there, run the wait script; if it is not, send once more by the same script, then stop and give the manual path if it still does not confirm.
- **anything else after one retry:** stop, say what the page showed, keep the prepared prompt, and give the manual path.

## The null-reply gate

A null reply is a pass that was sent and confirmed but got nothing back: the wait script reports `writing: false` and `busy: false` on six waits in a row (about four minutes with no reply started and nothing generating), a new chat's automatic "menu" got no answer, or the chat came back empty. Run this gate instead of waiting out five more checks:

1. **Check sign-in.** If the wait reports `signedOut: true`, or the page shows a sign-in screen, stop and ask the person to sign in again in that browser (signing out and back in clears a stale session). Never type a password or code. Retry once after they say they are signed in.
2. **Retry once in a new chat.** If signed in, say in one line that StoryEngine did not start a reply and you are sending once more in a new chat. Open the assistant's page, let the send script click Begin chat, send the same prompt, and wait as usual. Never retry in the chat that stalled, and never reload it.
3. **Second null reply: stop.** Ask the person to sign out of StoryEngine and back in, then say "retry". If that does not help, StoryEngine itself is not responding: keep the prompt, give the manual path, and note the time for the StoryEngine developers.

At most two automatic sends per pass. If a late reply later appears in the first chat, use whichever reply is complete and say which chat it came from. Each send counts against the StoryEngine account's message limits, which is why the gate stops after one retry.

## What StoryEngine's page does by itself

The start button shows "Begin" with the hidden label "Begin chat". The first seconds of a new chat are unpredictable: a user message and an assistant placeholder can flash and disappear, and on 12 December some chats received a "menu" message nobody typed (once after the prompt). A prompt sent in that window got no reply three times that morning. The send script therefore waits until the conversation has stopped changing for 3 seconds, and if a "menu" did appear it waits for that answer before sending. The page also shows a pasted multi-line prompt as a code block (it may label it "ts") and can show a user message twice. These are the page's own display, not extra sends: check the count of `.is-user` elements before and after a send, never the text on screen.

Since 14 December 2026 the assistants run on GPT-6.2: a reply often starts only after about two minutes of silence, with no generating sign, then takes about another minute to write. That silence is normal. Keep waiting, never resend into it, and tell the person once, after the first minute, that StoryEngine takes about three minutes per pass.

## Selectors this depends on

`textarea` (the message box), `button[aria-label="Submit"]`, `[role=log]` (the conversation), `.is-user` and `.is-assistant` (messages), the `__client_uat` cookie (sign-in state) and the `/chat/` path after Begin chat. If StoryEngine's page changes these, the scripts report a problem instead of guessing; update both copies of this file together.
