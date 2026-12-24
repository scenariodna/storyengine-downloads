#!/usr/bin/env python3
"""Tests for run_state.py and for the written rule and scripts it governs. Shared; keep copies identical.

These test the decision code and the package text. Whether a model reading the instructions
follows them is not something a unit test can show; the live checks cover that separately."""
from __future__ import annotations

import itertools
import re
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from run_state import ACTIONS, AUTOMATIC_SENDS, MAX_WAITS, explain, next_action  # noqa: E402

REF = HERE.parent / "references"
SENDING = {a for a, (sends, _) in ACTIONS.items() if sends}


class Decisions(unittest.TestCase):
    def test_silence_at_80_and_120_seconds_keeps_waiting(self):
        for waits in (2, 3):  # 40-second waits
            self.assertEqual(next_action(wait={"state": "no_text"}, waits=waits), "wait")

    def test_late_reply_is_read(self):
        self.assertEqual(next_action(wait={"state": "complete"}, waits=4), "read_reply")

    def test_bounded_wait_then_stop_without_sending(self):
        self.assertEqual(next_action(wait={"state": "no_text"}, waits=MAX_WAITS), "stop_uncertain_offer_choices")
        self.assertEqual(next_action(wait={"state": "pending"}, waits=MAX_WAITS + 3), "stop_uncertain_offer_choices")

    def test_empty_chat_after_reload_is_unknown_not_failure(self):
        act = next_action(wait={"state": "no_text"}, waits=MAX_WAITS, read={"reply_text": False, "prompt_visible": False})
        self.assertEqual(act, "stop_uncertain_offer_choices")
        self.assertFalse(explain(act)["sends_to_storyengine"])

    def test_prompt_not_confirmed_reads_then_never_resends(self):
        sent = {"dispatched": True, "confirmed": False}
        self.assertEqual(next_action(send=sent), "read_original_chat")
        self.assertEqual(next_action(send=sent, read={"prompt_visible": False, "reply_text": False}), "stop_uncertain_offer_choices")
        self.assertEqual(next_action(send=sent, read={"prompt_visible": True}), "wait")

    def test_opening_menu_unanswered_sends_nothing(self):
        self.assertEqual(next_action(send={"dispatched": False, "step": "assistant not responding"}), "stop_not_sent_offer_retry")

    def test_copy_button_on_empty_or_error_is_not_complete(self):
        self.assertEqual(next_action(wait={"state": "short"}, waits=1), "wait")
        self.assertEqual(next_action(wait={"state": "short"}, waits=MAX_WAITS), "stop_uncertain_offer_choices")
        self.assertEqual(next_action(wait={"state": "error"}, waits=1), "stop_error_offer_choices")

    def test_partial_and_complete(self):
        self.assertEqual(next_action(wait={"state": "partial"}, waits=3), "wait")
        self.assertEqual(next_action(wait={"state": "partial"}, waits=MAX_WAITS), "stop_partial_keep_text_offer_choices")
        self.assertEqual(next_action(wait={"state": "complete"}, read={"missing_sections": True}), "repair_in_same_chat")
        self.assertEqual(next_action(wait={"state": "complete"}, read={"missing_sections": True}, repairs=2), "stop_partial_keep_text_offer_choices")

    def test_signout_after_send_never_resends(self):
        self.assertEqual(next_action(wait={"state": "signed_out", "signedOut": True}, waits=2), "ask_sign_in_then_read_original")
        self.assertEqual(next_action(wait={"state": "no_text"}, waits=MAX_WAITS, read={"prompt_visible": False}), "stop_uncertain_offer_choices")

    def test_explicit_choice_is_the_only_resend_after_dispatch(self):
        self.assertEqual(next_action(choice="resend"), "resend_new_chat_keep_original")
        self.assertEqual(next_action(choice="paste"), "manual_paste_check_original_first")
        self.assertEqual(next_action(choice="wait"), "keep_waiting_new_window")

    def test_definite_non_dispatch_may_send(self):
        self.assertEqual(next_action(send={"dispatched": False, "step": "session not ready"}), "reload_page_and_send_once")
        self.assertEqual(next_action(send={"dispatched": False, "step": "signed out"}), "ask_sign_in_then_send")
        self.assertEqual(next_action(send={"dispatched": False, "step": "already sent; wait"}), "wait")

    def test_later_wait_is_authoritative_after_unconfirmed_send_or_already_sent(self):
        # Regression for the three calls reported against c973037f: a stale --send must not hide the wait state.
        unconfirmed = {"dispatched": True, "confirmed": False}
        already = {"dispatched": False, "step": "already sent; wait for or read the reply instead"}
        self.assertEqual(next_action(send=unconfirmed, read={"prompt_visible": True, "reply_text": True}, wait={"state": "complete", "waits": 4}, waits=4), "read_reply")
        self.assertEqual(next_action(send=unconfirmed, read={"prompt_visible": True}, wait={"state": "no_text", "waits": 8}, waits=8), "stop_uncertain_offer_choices")
        self.assertEqual(next_action(send=already, wait={"state": "complete", "waits": 4}, waits=4), "read_reply")
        self.assertEqual(next_action(send=already, wait={"state": "partial", "waits": 8}, waits=8), "stop_partial_keep_text_offer_choices")
        self.assertEqual(next_action(send=already, wait={"state": "no_text", "waits": 2}, waits=2), "wait")
        self.assertEqual(next_action(send=already), "wait")

    def test_cli_matches_reported_calls(self):
        import json, subprocess
        calls = [(['--send', '{"dispatched":true,"confirmed":false}', '--read', '{"prompt_visible":true,"reply_text":true}', '--wait', '{"state":"complete","waits":4}', '--waits', '4'], "read_reply"),
                 (['--send', '{"dispatched":true,"confirmed":false}', '--read', '{"prompt_visible":true}', '--wait', '{"state":"no_text","waits":8}', '--waits', '8'], "stop_uncertain_offer_choices"),
                 (['--send', '{"dispatched":false,"step":"already sent; wait for or read the reply instead"}', '--wait', '{"state":"complete","waits":4}', '--waits', '4'], "read_reply")]
        for args, want in calls:
            out = subprocess.run([sys.executable, "-I", str(HERE / "run_state.py"), *args], capture_output=True, text=True, check=True).stdout
            self.assertEqual(json.loads(out)["action"], want, args)

    def test_missing_dispatch_field_counts_as_dispatched(self):
        self.assertNotIn(next_action(send={"step": "session not ready"}), SENDING)

    def test_no_observation_after_dispatch_ever_sends(self):
        states = ["pending", "no_text", "partial", "short", "error", "signed_out", "complete", "unknown", None]
        reads = [None, {}, {"reply_text": False, "prompt_visible": False}, {"reply_text": True}, {"prompt_visible": True}, {"missing_sections": True}]
        sends = [None, {"dispatched": True, "confirmed": True}, {"dispatched": True, "confirmed": False}, {"confirmed": False}, {}]
        for state, read, send, waits in itertools.product(states, reads, sends, range(0, 12)):
            wait = None if state is None else {"state": state, "signedOut": state == "signed_out"}
            act = next_action(send=send, wait=wait, waits=waits, read=read)
            self.assertNotIn(act, SENDING, (state, read, send, waits))

    def test_automatic_sends_only_follow_non_dispatch(self):
        self.assertEqual(AUTOMATIC_SENDS, {"ask_sign_in_then_send", "reload_page_and_send_once"})
        self.assertEqual(SENDING - AUTOMATIC_SENDS, {"resend_new_chat_keep_original"})


class PackageText(unittest.TestCase):
    """The shipped rule and scripts say the same thing as the code."""

    def setUp(self):
        self.run = (REF / "storyengine-browser-run.md").read_text(encoding="utf-8")
        self.js = re.findall(r"```js\n(.*?)```", self.run, re.S)

    def test_rule_section_present(self):
        for need in ("## After you press send", "`scripts/run_state.py`", "there is no automatic resend after an attempted send", "A Copy or Retry button alone does not prove a finished reply", "Never pick one for them", "At most two sends per pass"):
            self.assertIn(need, self.run)

    def test_table_sends_only_where_code_sends(self):
        rows = [r for r in self.run.splitlines() if r.startswith("| ") and r.count("|") == 4 and not r.startswith("| What") and not r.startswith("| ---")]
        yes = [r for r in rows if r.rstrip(" |").split("|")[-1].strip().startswith("Yes")]
        self.assertEqual(len(yes), 3)
        self.assertTrue(all(("dispatched: false" in r or "chooses to resend" in r) for r in yes))

    def test_no_resend_after_unknown_anywhere(self):
        banned = [r"empty chat after a reload[^.;()\n]{0,40}send once", r"confirmed failure", r"if it is not, send once more", r"null-reply gate",
                  r"retry once in a new chat", r"after about 80 seconds[^.\n]*send", r"Send once into a new chat"]
        for p in REF.rglob("*.md"):
            if p.name in {"release-notes.md", "provenance.md"}:
                continue
            text = p.read_text(encoding="utf-8")
            for b in banned:
                self.assertIsNone(re.search(b, text, re.I), f"{p.name}: {b}")

    def test_wait_script_reports_state_not_copy_alone(self):
        wait = self.js[1]
        self.assertIn("MIN_REPLY = 200", wait)
        self.assertIn("state", wait)
        self.assertRegex(wait, r"o\.chars < MIN_REPLY \? 'short'")
        self.assertRegex(wait, r"'error'")

    def test_send_script_reports_dispatch(self):
        send = self.js[0]
        self.assertEqual(send.count("dispatched = true;"), 1)
        self.assertLess(send.index("dispatched = true;"), send.index("submit.click();"))
        self.assertIn("return { ok: false, dispatched: true, confirmed: false, step: 'prompt not confirmed", send)
        for step in ("sign-in page", "signed out", "session not ready", "assistant not responding"):
            self.assertRegex(send, r"dispatched: false, step: '" + step)

    def test_lesson_pack_scripts_match_when_present(self):
        lp = REF / "lesson-pack.md"
        if lp.exists():
            self.assertEqual(re.findall(r"```js\n(.*?)```", lp.read_text(encoding="utf-8"), re.S), self.js)


if __name__ == "__main__":
    unittest.main(verbosity=1)
