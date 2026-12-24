# Running a StoryEngine Sandbox pass in the browser

Shared by StoryEngine Integration (clients) and StoryEngine Workshop (students). Keep the two copies identical.

Use these scripts for every automatic pass, whether it sends a full prompt or answers an assistant's menu by label. They replace natural-language page searches (the sidebar lists every past chat and floods the result), form fills, screenshots and spaced length checks. A pass is about six tool calls: load the browser tools in one search, get the tab context, open the assistant, send, wait (again only if not done), and read the reply once as page text.

## Open the assistant

Open the assistant's own page from the gateway (https://storyengine.scenariodna.com/), matching it by its visible name. Never invent a deep link. Reuse the conversation the pass belongs to when one is open; otherwise the send script starts a new chat with Begin chat.

## Send

Send the prompt text only: no code-fence label (such as `ts` or `text`) and no leading or trailing backticks. Paste the approved text between the backticks; escape any backtick or `${` in it. The script reports "signed out" when the StoryEngine sign-in cookie shows no session (a signed-out assistant page renders blank), clicks Begin chat when it is there, waits for the new chat page (which can swap its message box a moment after it opens), and waits until StoryEngine has taken the message (a new user message, the message box cleared, or a reply starting). It clicks Submit once and reports `dispatched: true` from that moment: if nothing confirms within ten seconds it reports "prompt not confirmed" and never clicks again. Every stop before Submit reports `dispatched: false`, meaning nothing reached StoryEngine. When the last message in the conversation is already this prompt, it sends nothing and reports "already sent".

```js
await (async () => {
  const PROMPT = `PASTE THE APPROVED PROMPT HERE`;
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  // Wait up to 10 seconds for the page to finish loading (a message box or a Begin chat button).
  for (let i = 0; i < 40 && !document.querySelector('textarea') && ![...document.querySelectorAll('button')].some(b => /^\s*begin( chat)?\s*$/i.test(b.textContent || '')); i++) await sleep(250);
  if (document.querySelector('input[type=password]')) return { ok: false, dispatched: false, step: 'sign-in page' };
  if (/(^|; )__client_uat=0(;|$)/.test(document.cookie)) return { ok: false, dispatched: false, step: 'signed out' };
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
  if (!document.querySelector('textarea')) return { ok: false, dispatched: false, step: 'session not ready' };
  if (isMenuOnly()) {
    const done = () => { const a = [...(document.querySelector('[role=log]')?.querySelectorAll('.is-assistant') || [])].pop(); return a && [...a.querySelectorAll('button')].some(b => /copy|retry/i.test(b.textContent + (b.getAttribute('aria-label') || ''))) && !/Generating response|Composing answer/i.test(document.querySelector('[role=log]')?.innerText || ''); };
    for (let i = 0; i < 120 && !done(); i++) await sleep(500);
    if (!done()) return { ok: false, dispatched: false, step: 'assistant not responding' };
    await sleep(1000);
  }
  const log = () => document.querySelector('[role=log]');
  const users = () => log()?.querySelectorAll('.is-user').length || 0;
  const norm = t => (t || '').replace(/\s+/g, ' ').trim();
  const lastUser = [...(log()?.querySelectorAll('.is-user') || [])].pop();
  if (lastUser && norm(lastUser.innerText) === norm(PROMPT)) {
    const after = [...(log()?.querySelectorAll('.is-user,.is-assistant') || [])].slice(-1)[0];
    window.__seRun = { assistants0: (log()?.querySelectorAll('.is-assistant').length || 0) - (after && after.classList.contains('is-assistant') ? 1 : 0), waits: 0 };
    return { ok: true, sent: false, dispatched: false, step: 'already sent; wait for or read the reply instead' };
  }
  const users0 = users();
  let dispatched = false;
  window.__seRun = { assistants0: document.querySelector('[role=log]')?.querySelectorAll('.is-assistant').length || 0, waits: 0 };
  for (let attempt = 1; attempt <= 3; attempt++) {
    const ta = document.querySelector('textarea');
    if (!ta) { await sleep(1500); continue; }
    if (dispatched) break;
    Object.getOwnPropertyDescriptor(HTMLTextAreaElement.prototype, 'value').set.call(ta, PROMPT);
    ta.dispatchEvent(new Event('input', { bubbles: true }));
    await sleep(400);
    const submit = document.querySelector('button[aria-label="Submit"]');
    if (!submit) return { ok: false, dispatched: false, step: 'no Submit button; nothing was sent' };
    dispatched = true;
    submit.click();
    // Confirm by any sign that StoryEngine took the message: a new user message, the box cleared, or a reply starting.
    const took = () => users() > users0 || !(document.querySelector('textarea')?.value || '').trim() || /Generating response|Composing answer/i.test(log()?.innerText || '') || (log()?.querySelectorAll('.is-assistant').length || 0) > window.__seRun.assistants0;
    for (let i = 0; i < 40; i++) { await sleep(250); if (took()) return { ok: true, sent: true, dispatched: true, confirmed: true, attempt }; }
    return { ok: false, dispatched: true, confirmed: false, step: 'prompt not confirmed: read the chat, do not send again' };
  }
  return { ok: false, dispatched, confirmed: false, step: dispatched ? 'prompt not confirmed: read the chat, do not send again' : 'session not ready' };
})()
```

## Wait

Checks inside the page every 2 seconds for up to 40 seconds and returns a `state`: complete (stopped growing, Copy or Retry shown, and at least 200 characters), partial, pending, no_text, short, error or signed_out. Only complete is a finished reply; a Copy button on an empty, short or error message is not. When the state is not complete, run it again, up to eight times in all (about five minutes), with one short progress line after each, then follow "After you press send".

**Never reload, navigate away from or close the StoryEngine tab while a reply is generating.** StoryEngine saves a new conversation only when its first reply finishes: a reload mid-reply loses the prompt and the reply, leaves an empty chat with no title, and costs a whole extra pass (seen in a live run on 12 December 2026). Read the page with the page-text tool only; it does not reload. Never resend while a reply is generating or before the conversation has been read.

```js
await (async () => {
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  const run = window.__seRun || { assistants0: 0 };
  // A real reply runs to thousands of characters. Copy and Retry buttons also appear on empty, short and error
  // messages, so they never prove a finished reply on their own.
  const MIN_REPLY = 200;
  const ERROR = /something went wrong|an error occurred|error generating|failed to (generate|respond|load|fetch)|network error|request failed|try again later/i;
  const look = () => {
    const l = document.querySelector('[role=log]');
    const msgs = l ? [...l.querySelectorAll('.is-assistant')] : [];
    const m = msgs.length > run.assistants0 ? msgs[msgs.length - 1] : null;
    const text = m ? (m.innerText || '').trim() : '';
    return {
      busy: !!(l && /Generating response|Composing answer/i.test(l.innerText || '')),
      chars: text.length,
      controls: !!m && [...m.querySelectorAll('button')].some(b => /copy|retry/i.test((b.textContent || '') + (b.getAttribute('aria-label') || ''))),
      error: text.length < 2000 && ERROR.test(text),
      signedOut: /(^|; )__client_uat=0(;|$)/.test(document.cookie)
    };
  };
  const end = Date.now() + 40000;
  let last = -1, same = 0, o = look();
  while (Date.now() < end) {
    o = look();
    same = (o.chars === last && !o.busy && o.controls) ? same + 1 : 0;
    last = o.chars;
    // A settled message under MIN_REPLY may be a placeholder: keep watching for the full 40 seconds.
    if ((same >= 2 && o.chars >= MIN_REPLY) || o.signedOut || (o.error && !o.busy)) break;
    await sleep(2000);
  }
  const settled = same >= 2;
  const state = o.signedOut ? 'signed_out'
    : (o.error && !o.busy) ? 'error'
    : o.busy ? (o.chars ? 'partial' : 'pending')
    : !settled ? (o.chars ? 'partial' : 'no_text')
    : o.chars < MIN_REPLY ? 'short'
    : 'complete';
  run.waits = (run.waits || 0) + 1; window.__seRun = run;
  return { state, done: state === 'complete', waits: run.waits, chars: o.chars, writing: o.chars > 0, busy: o.busy, signedOut: o.signedOut };
})()
```

## Read

Read the reply once with the page-text tool. Leave the tab open.

## After you press send

Once Submit may have been pressed, nothing on the page proves that StoryEngine did not run the prompt: not silence, not an empty chat after a reload, not a sign-out, not an error line, not a missing prompt. A Copy or Retry button alone does not prove a finished reply either. So there is no automatic resend after an attempted send. A send happens only when the send script reports `dispatched: false` (it stopped before pressing Submit, so nothing reached StoryEngine), or when the person chooses to resend after being told it may start a second run. This skill cannot see whether StoryEngine runs or counts a prompt twice, and says nothing about duplicate protection or billing.

`scripts/run_state.py` holds this rule as code: give it the script's result (`--send '<result>'`, or `--wait '<result>' --waits N`, plus `--read '{"reply_text": true}'` after reading the chat) and it prints the next action, whether it sends anything, and what to tell the person. Run it whenever a script reports anything other than a confirmed send or a complete reply. Without code execution (ChatGPT agent mode), follow the table by hand.

| What the scripts or the page show | Next action | Sends? |
| --- | --- | --- |
| Send: `dispatched: false`, signed out or sign-in page | Ask the person to sign in themselves (never type a password or code), then send once | Yes, nothing was sent before |
| Send: `dispatched: false`, session not ready | Reload the assistant page once, then send once | Yes, nothing was sent before |
| Send: `dispatched: false`, assistant not responding (its opening menu got no answer) | Keep the prompt; offer to try again later or the paste route; open no more chats | No |
| Send: `dispatched: false`, already sent | Wait, then read | No |
| Send: `dispatched: true`, not confirmed | Read the original chat. Prompt or reply visible: wait. Neither: outcome unknown (below) | No |
| Wait: `state` pending, no_text, partial or short, under eight waits | Wait again, one short progress line. Silence at 80 or 120 seconds is normal | No |
| Wait: `state` complete | Read the reply once. A section the reply needs is cut off: ask for only that section in the same chat, at most two times | No new prompt |
| Wait: `state` signed_out | Ask the person to sign in themselves, then read the original chat. Do not resend, even if the prompt is not visible | No |
| Wait: `state` error | Keep the chat and its link (it may still have run); offer the three choices below | No |
| Eight waits (about five minutes) with a partial reply | Keep the chat and the text so far; offer to read it later or the paste route | No |
| Eight waits with nothing, a short message, or an empty chat after a reload | Outcome unknown; offer the three choices below | No |
| The person chooses to resend | Send once in a new chat; keep the original chat and its link; use whichever reply is complete | Yes, by their choice |

**The three choices, in plain words:** StoryEngine has not given a finished answer in their StoryEngine tab yet, it may still answer there, and the prompt is kept. They can keep waiting (they say "read it" and you read that chat; at most eight more waits), resend once in a new chat (it can start a second run, and each send counts toward their StoryEngine message limits), or paste it themselves after checking that chat. Never pick one for them.

Never reload, leave or close the StoryEngine tab while a reply is generating. A reply still writing after eight waits stays in their tab: say so, and offer to read it when they say "read it". At most two sends per pass in all.

## What StoryEngine's page does by itself

The start button shows "Begin" with the hidden label "Begin chat". The first seconds of a new chat are unpredictable: a user message and an assistant placeholder can flash and disappear, and on 12 December some chats received a "menu" message nobody typed (once after the prompt). A prompt sent in that window got no reply three times that morning. The send script therefore waits until the conversation has stopped changing for 3 seconds, and if a "menu" did appear it waits for that answer before sending. The page also shows a pasted multi-line prompt as a code block (it may label it "ts") and can show a user message twice. These are the page's own display, not extra sends: check the count of `.is-user` elements before and after a send, never the text on screen.

Since 14 December 2026 the assistants run on GPT-6.2: a reply often starts only after about two minutes of silence, with no generating sign, then takes about another minute to write. That silence is normal. Keep waiting, never resend into it, and tell the person once, after the first minute, that StoryEngine can take a few minutes before it starts writing.

## Selectors this depends on

`textarea` (the message box), `button[aria-label="Submit"]`, `[role=log]` (the conversation), `.is-user` and `.is-assistant` (messages), the `__client_uat` cookie (sign-in state) and the `/chat/` path after Begin chat. If StoryEngine's page changes these, the scripts report a problem instead of guessing; update both copies of this file together.
