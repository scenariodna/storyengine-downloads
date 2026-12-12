# StoryEngine approved client skills

Approved downloads and the Claude client marketplace live here. Development, experiments and reviews remain in a separate private repository. Nothing here reads from that repository automatically.

## Claude: install once, receive approved updates

1. Open Claude → Plugins → Add → Add marketplace.
2. Paste `https://github.com/scenariodna/storyengine-downloads`.
3. Add **Storyengine integration** and **Storyengine inputs** from this marketplace.
4. In **Add → Manage marketplaces**, keep **Sync automatically** on.
5. If you previously uploaded the ZIPs, disable those **Local uploads / My Uploads** copies once the marketplace copies are active. Keep one active copy of each skill.
6. Start a new chat: **StoryEngine Integration: Help me investigate [topic].**

Integration guides the research workflow and living workbook. Inputs helps interpret pasted StoryEngine outputs. Under Manage marketplaces, **Check for updates** refreshes the approved version now. This sync is for Claude accounts that offer Add marketplace; use the ZIPs below if it is unavailable.

## Manual downloads

- [ChatGPT Integration](https://github.com/scenariodna/storyengine-downloads/releases/latest/download/storyengine-integration-chatgpt.zip)
- [Claude Integration](https://github.com/scenariodna/storyengine-downloads/releases/latest/download/storyengine-integration-claude.zip)
- [Claude Inputs](https://github.com/scenariodna/storyengine-downloads/releases/latest/download/storyengine-inputs-claude.zip)
- [Perplexity Audit Gate](https://github.com/scenariodna/storyengine-downloads/releases/latest/download/storyengine-audit-gate-perplexity.zip)

ChatGPT and Perplexity ZIP downloads do not update already installed copies automatically. Replace the existing upload when an approved update is available.

The client page at https://www.scenariodna.com/skilldownloads retains its password. These approved files and marketplace sources are public.

## Maintaining approved releases

Develop and test privately. Obtain Tim's approval before copying changes here. Updating the public marketplace source can automatically reach subscribed Claude users and is publication.

After approval:
1. Copy the approved Claude package contents to the corresponding plugin folder and update its plugin version.
2. Put the complete four-package download set in `approved/`; update the catalog checksums.
3. Run the package and marketplace consistency checks.
4. Use **Actions → Check and publish downloads → Run workflow**, with **Publish** enabled, to publish the checked downloads.
5. Verify the downloads and installed sync. Record the result in the private repository.

Normal private commits never publish. Public marketplace source and ZIP releases must both be updated deliberately after approval. Keep earlier approved releases for rollback.

© scenarioDNA. Public availability does not change usage terms.
