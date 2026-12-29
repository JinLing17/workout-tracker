# Workout-Tracker

- The repo is in English: README, docs, issues, pull requests, commit messages, new comments. The app is bilingual, its texts are written in German in `prototype/index.html` and translated in `prototype/en.js`.
- Workflow: issue, branch, pull request into the release branch (`release/0.1.2`), release branch into `main` by pull request. Never commit to `main` directly. Changes that only touch README, docs or workflows go into `main` by pull request without a release. Every other merge into `main` publishes the web app and a release with APK. Details: [docs/decisions.md](docs/decisions.md), "Workflow and releases".
- Whatever users notice gets a line at the top of `CHANGELOG.md` and the German one at the same position in `CHANGELOG.de.md`, in the same pull request.
- Read [docs/decisions.md](docs/decisions.md) before changing the user interface or behavior. It holds all decisions and what is not implemented yet. Add new decisions there and update sections once implemented.
- References (screenshots of Hevy and Strong): `docs/referenz/`, only on the development machine. Never commit material from other companies, the repo is public. Market research: `docs/market-research.md`.
- The only source of the user interface is `prototype/index.html`. `app/www/` is generated from it, do not edit it directly.
