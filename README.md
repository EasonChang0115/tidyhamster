# Tidy Hamster／糰糰整理 policies and support

This public repository contains only the public policy and support website for Tidy Hamster (糰糰整理), bundle ID `com.tidyhamster.app`. Canonical legal content comes from the private `photo-cleaner` repository’s `docs/legal`; its internal research, release gates, checklists, unresolved EU launch fields and development notes are not published here.

Website: https://easonchang0115.github.io/tidyhamster/

## Stable URLs

Each language directory (`zh-hant`, `zh-hans`, `en`, `ja`, `ko`) permanently provides:

- `/{language}/index.html`
- `/{language}/legal/terms.html`
- `/{language}/legal/privacy.html`
- `/{language}/legal/refund.html`
- `/{language}/legal/accessibility.html`
- `/{language}/support.html`

All paths are relative to `/tidyhamster`. The root home page selects the first supported browser language, falling back to English. Explicit language pages stay in the chosen language. Every page has language links to the same document. Translated legal documents link to the authoritative Traditional Chinese version.

## Maintain and publish

1. Finalize changes in `photo-cleaner/docs/legal`; confirm real release behavior, provider details and retention before publication. Never publish its README or checklist.
2. Update the reviewed public Markdown snapshots in `content/{language}/`, keeping all five versions aligned. Simplified Chinese uses mainland wording; Japanese uses polite forms; Korean uses formal polite forms. App names: 糰糰整理 / 团团整理 / Tidy Hamster. Mascot: 糰糰 / 团团 / Dandan / ダンダン / 단단.
3. For policy changes, update `DATE` and version metadata in `build.py`. Run `python3 build.py`, then `python3 check.py`. Generated HTML is checked in so Pages requires no framework/build service.
4. `versions/{date}/{language}/legal/` retains immutable snapshots; do not replace past snapshots. `/versions/` lists the versions. When adding a new version, keep existing entries in that index.
5. Push to `main`. GitHub Pages publishes the branch root, with HTTPS enforced and `.nojekyll`. Check each locale’s six URLs returns HTTPS 200 after deployment.

Version 1.0 is effective **2026-12-21**. Recheck policy accuracy and update version/date if behavior changes at store launch. Sentry and PostHog are not enabled in this version. Production purchase configuration is not yet enabled as of this publication; update the policy and store disclosures before release. The initial store release excludes the EU.

The site uses no analytics, advertising trackers or external font services. GitHub Pages supplies hosting. Nunito Bold is bundled from the App with its OFL notice in `assets/`; CJK text uses system fonts; the icon comes from the App’s icon asset.
