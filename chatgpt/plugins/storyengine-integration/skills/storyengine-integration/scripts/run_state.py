#!/usr/bin/env python3
"""What to do after a StoryEngine send or wait. Shared by Integration and Workshop; keep copies identical.

The send and wait scripts in references/storyengine-browser-run.md only report what the page
shows. This file turns that report into the next step, so the rule is code, not memory:

  python3 scripts/run_state.py --send '<send script result>'
  python3 scripts/run_state.py --wait '<wait script result>' --waits 3
  python3 scripts/run_state.py --wait '<...>' --waits 8 --read '{"reply_text": false}'
  python3 scripts/run_state.py --choice resend        (only after the person chose it)

The rule: once the prompt may have been dispatched, nothing seen on the page proves that
StoryEngine did not run it (an empty chat after a reload, silence, a sign-out, an error line,
a missing prompt), and a Copy button alone does not prove a finished reply. So no automatic
resend after an attempted send, ever. A second send happens only when the send script
reports it never pressed Submit (dispatched: false), or when the person chooses it after being
told it may start a second run. This skill cannot see whether StoryEngine runs or counts a
prompt twice; nothing here claims duplicate protection or billing behavior.
Standard library only.
"""
from __future__ import annotations

import argparse
import json
import sys

MAX_WAITS = 8  # about five minutes of 40-second waits; never wait longer without the person
MAX_REPAIRS = 2

# Every action, with whether it sends anything to StoryEngine and what to tell the person.
ACTIONS = {
    "read_reply": (False, "Read the reply once with the page-text tool."),
    "repair_in_same_chat": (False, "Ask for only the missing section in the same chat; this follows a finished reply and is not a resend."),
    "wait": (False, "Run the wait script again; one short progress line."),
    "ask_sign_in_then_send": (True, "Nothing was sent. Ask the person to sign in themselves, then send once."),
    "reload_page_and_send_once": (True, "Nothing was sent (no message box). Reload the assistant page once and send once."),
    "stop_not_sent_offer_retry": (False, "Nothing was sent; StoryEngine did not answer its opening menu. Keep the prompt; offer to try again later or the paste route. Open no more chats."),
    "read_original_chat": (False, "Submit was pressed but not confirmed. Read the original chat before anything else; do not send again."),
    "ask_sign_in_then_read_original": (False, "Signed out after the send. Ask the person to sign in themselves, then read the original chat. Do not resend: the prompt may have run."),
    "stop_error_offer_choices": (False, "StoryEngine shows an error in the chat. Keep the chat and its link; the prompt may still have run. Offer: wait and read later, resend in a new chat, or paste it themselves."),
    "stop_partial_keep_text_offer_choices": (False, "A reply has started but is not finished. Keep the chat and the text so far; offer to read it later, or the paste route."),
    "stop_uncertain_offer_choices": (False, "Outcome unknown. Keep the chat open and its link; it may still answer there. Offer: keep waiting, resend once in a new chat (it can start a second run and counts toward their message limits), or paste it themselves after checking that chat."),
    "resend_new_chat_keep_original": (True, "The person chose to resend. Send once in a new chat; keep the original chat and its link, and use whichever reply is complete."),
    "manual_paste_check_original_first": (False, "Give the prompt and the gateway link; tell the person to check the original chat first."),
    "keep_waiting_new_window": (False, "The person chose to wait. Run up to eight more waits, then stop again."),
}
AUTOMATIC_SENDS = {"ask_sign_in_then_send", "reload_page_and_send_once"}  # only when nothing was dispatched


def next_action(send: dict | None = None, wait: dict | None = None, waits: int = 0, read: dict | None = None,
                choice: str | None = None, repairs: int = 0) -> str:
    """Return one key of ACTIONS. Unknown or missing evidence never yields a send."""
    if choice == "resend":
        return "resend_new_chat_keep_original"
    if choice == "paste":
        return "manual_paste_check_original_first"
    if choice == "wait":
        return "keep_waiting_new_window"
    if send is not None:
        if send.get("dispatched") is False:  # must be explicitly false; a missing field counts as dispatched
            step = str(send.get("step", ""))
            if "already sent" in step:
                if wait is None:
                    return "wait"
                send = None  # the prompt is in the chat: from here the wait result decides (below)
            elif "sign-in" in step or "signed out" in step:
                return "ask_sign_in_then_send"
            elif "session not ready" in step:
                return "reload_page_and_send_once"
            elif "not responding" in step:
                return "stop_not_sent_offer_retry"
            else:
                return "stop_uncertain_offer_choices"
    if send is not None:
        if not send.get("confirmed") and wait is None:
            if read is None:
                return "read_original_chat"
            return "wait" if (read.get("prompt_visible") or read.get("reply_text")) else "stop_uncertain_offer_choices"
        if wait is None:
            return "wait"
        # Once a wait has run, its state is authoritative; the earlier send result can no longer end the decision.
    if wait is None:
        return "stop_uncertain_offer_choices"
    state = wait.get("state")
    if state == "complete":
        if read and read.get("missing_sections"):
            return "repair_in_same_chat" if repairs < MAX_REPAIRS else "stop_partial_keep_text_offer_choices"
        return "read_reply"
    if state == "signed_out" or wait.get("signedOut"):
        return "ask_sign_in_then_read_original"
    if state == "error":
        return "stop_error_offer_choices"
    if state in {"pending", "no_text", "partial", "short"} and waits < MAX_WAITS:
        return "wait"
    if state == "partial" or (read and read.get("reply_text")):
        return "stop_partial_keep_text_offer_choices"
    return "stop_uncertain_offer_choices"


def explain(action: str) -> dict:
    sends, say = ACTIONS[action]
    return {"action": action, "sends_to_storyengine": sends, "automatic": action in AUTOMATIC_SENDS, "say": say}


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--send"); ap.add_argument("--wait"); ap.add_argument("--read")
    ap.add_argument("--waits", type=int, default=0); ap.add_argument("--repairs", type=int, default=0)
    ap.add_argument("--choice", choices=["resend", "paste", "wait"])
    a = ap.parse_args()
    load = lambda s: json.loads(s) if s else None
    try:
        act = next_action(load(a.send), load(a.wait), a.waits, load(a.read), a.choice, a.repairs)
    except (ValueError, AttributeError) as exc:
        sys.exit(f"Could not read the script result: {exc}")
    print(json.dumps(explain(act)))
