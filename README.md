# Tidy Hamster／糰糰整理 policies and support

This public repository contains only the public policy and support website for Tidy Hamster (糰糰整理), bundle ID `com.tidyhamster.app`. Canonical legal content comes from the private `photo-cleaner` repository’s `docs/legal`; its internal research, release gates, checklists, unresolved EU launch fields and development notes are not published here.

Website: https://easonchang0115.github.io/tidyhamster/

## Stable URLs

The root `https://easonchang0115.github.io/tidyhamster/` picks a language from the browser (Traditional Chinese, Simplified Chinese, English, Japanese or Korean; English when no match). Each language directory (`zh-hant`, `zh-hans`, `en`, `ja`, `ko`) permanently provides:

- `/{language}/index.html` – App landing page (features, privacy, pricing, FAQ, download)
- `/{language}/support.html`
- `/{language}/legal/terms.html`
- `/{language}/legal/privacy.html`
- `/{language}/legal/refund.html`
- `/{language}/legal/accessibility.html`

All paths are relative to `/tidyhamster`. Explicit language pages never redirect. Every page links to the same document in the other languages, and translated legal documents state that the Traditional Chinese version prevails and link to it. These paths are used inside the App and in App Store Connect; do not rename them.

## Files

- `content/{language}/*.md` – reviewed public policy and support text.
- `site_copy.py` – landing-page copy, prices and `APP_STORE_URL`.
- `build.py` – generates every page; `check.py` validates links, languages, headings, images and that no internal notes were published.
- `fonts.py` – subsets the App’s Huninn and Nunito fonts to the characters the pages use (needs `pip install fonttools brotli`).
- `assets/` – stylesheet, App icon, 糰糰 poses (background removed), App screenshots, official Apple badges, fonts and OFL licenses.

## Maintain and publish

1. Finalize policy changes in `photo-cleaner/docs/legal` first and confirm real release behavior, providers and retention. Never publish its README, checklist or EU-only fields.
2. Update `content/{language}/` keeping all five versions aligned. App names: 糰糰整理 / 团团整理 / Tidy Hamster; mascot: 糰糰 / 团团 / Dandan / ダンダン / 단단.
3. For a new policy version update `DATE` in `build.py`. Snapshots in `versions/{date}/` are never replaced.
4. Run `python3 build.py`, then `python3 fonts.py <photo-cleaner>/assets/fonts` if text changed, then `python3 check.py`. Generated HTML is committed; Pages publishes the `main` root with `.nojekyll`.
5. After pushing, check every URL above returns HTTPS 200.

## At App Store launch

- Set `APP_STORE_URL` in `site_copy.py`; the badge then links to the App Store and the “coming soon” line disappears.
- Prices on the landing page are base prices (US$1.99 / US$9.99 / US$19.99; Taiwan NT$60 / NT$300 / NT$590). Recheck them against App Store Connect.
- Screenshots: Simplified Chinese reuses the Traditional Chinese App screens; Japanese and Korean reuse the English screens until the App ships those languages. Replace `assets/shots/` per language when available (600 px wide WebP from the simulator).
- Version 1.0 of the policies is effective **2026-12-21**. If release behavior changes (purchases, Sentry/PostHog, markets), update policies and publish a new version. The initial release is iOS only and excludes the EU.

The site uses no analytics, advertising trackers, cookies or external font services. GitHub Pages hosts it. The Download on the App Store badges are Apple’s official artwork, unmodified.
