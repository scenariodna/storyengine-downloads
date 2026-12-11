# StoryEngine approved downloads

This is the download shelf for scenarioDNA client skills. Working files and unfinished changes stay in the private StoryEngine skills repository. Student Workshop releases stay in the separate Analyzing Trends repository.

The website at https://www.scenariodna.com/skilldownloads keeps its existing password. These downloadable files are public: anyone with a direct file link can download them.

## Get the current approved files

- [ChatGPT Integration](https://github.com/scenariodna/storyengine-downloads/releases/latest/download/storyengine-integration-chatgpt.zip)
- [Claude Integration](https://github.com/scenariodna/storyengine-downloads/releases/latest/download/storyengine-integration-claude.zip)
- [Claude Inputs](https://github.com/scenariodna/storyengine-downloads/releases/latest/download/storyengine-inputs-claude.zip)
- [Perplexity Audit Gate](https://github.com/scenariodna/storyengine-downloads/releases/latest/download/storyengine-audit-gate-perplexity.zip)

These addresses stay the same when a new approved release is published. They do not update skills already installed in ChatGPT or Perplexity.

## Release an improvement

1. Develop the change in the private repository. Test it with representative StoryEngine examples in the intended app.
2. Put the approved ZIP files in `approved/`, keeping the four filenames unchanged. Update `approved/catalog.json` with their real versions and SHA-256 file checksums. Keep all four files in each release, including unchanged ones.
3. GitHub checks the files and runs the tests included in each skill. A normal file change does not change the website downloads.
4. When ready, open **Actions → Check and publish downloads → Run workflow**. Use **main** and turn on **Publish these checked files to the website download links**.
5. The files are checked again. GitHub publishes the complete release only after the uploaded files have also been verified. The existing website buttons then deliver those files. No Squarespace upload or button edit is needed.

The starting files are the same client versions previously offered on the website: Integration 1.3.5 for ChatGPT and Claude, Inputs 1.2.6, and Audit Gate 1.3.5. Newer experimental versions have not been substituted.

## What the checks establish

They check file integrity, archive contents, skill identity, version agreement, and the tests included in the packages. They do not establish the quality of live AI answers, whether an account can install a skill, or whether a live StoryEngine run succeeded. Test those separately before approving an improvement.

## Go back to an earlier release

Keep previous releases. To restore one, open it under **Releases**, choose **Edit**, mark it as the latest release and save. Check that all four downloads are present before doing so. The same website buttons will then serve the earlier files.

© scenarioDNA. Public download availability does not change the skills' usage terms.
