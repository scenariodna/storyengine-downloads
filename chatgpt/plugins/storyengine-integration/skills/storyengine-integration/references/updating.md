# Updating the standalone skill

Use for an explicit user request to update or verify StoryEngine Integration. Ordinary research should not trigger an update.

Keep the same installed name `storyengine-integration`. Read the actual current version from accessible SKILL.md metadata and release.json, not from the user's requested version or an unrelated attachment. An uploaded ZIP does not prove saved installation or runtime activation.

Use the native supported update mechanism for the active host. If file editing is available, target one known standalone skill directory. If multiple installations exist and the intended target is unclear, ask which one. Do not modify plugin caches or update unrelated global configuration. If the skill came from a plugin, its saved distribution is managed through that plugin rather than a standalone replacement.

Preserve client research, chats, project knowledge, exports, sources and handoffs. Back up the entire old standalone skill outside skill-discovery folders before replacing it. Preserve additional files and flag custom method edits for review. The optional `scripts/update_skill.py` previews a local update by default; `--apply` applies it with backup and failure recovery. Python is not needed for manual folder replacement or for the analytical workflow.

Do not say installation succeeded unless the supported persistence action actually completed and the saved files/version were inspected. Existing chat instructions may still be old; recommend a fresh chat and explicit skill selection. In Codex, local skill changes are detected automatically; restart when an update is not visible.

If the runtime cannot persist a saved skill, explain that limit and use the supplied manual method-file fallback when the user wants it. Explicitly using an attached method can run the workflow in this chat; it is different from updating a saved skill.

After an update, report the saved version/path, backup path, retained custom content and any remaining activation step. Verify the manual round trip with fictional material, no external submissions, and no inference that a prepared return prompt has been executed. Keep the old package available for rollback.
