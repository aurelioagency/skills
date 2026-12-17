# Aurelio Agency — Agent Skills

A collection of reusable skills for AI coding agents (Claude Code, Codex, and similar harnesses). Each skill lives in its own folder with a `SKILL.md` entry point plus its bundled references, scripts, and templates.

## Available skills

| Skill | Description |
|---|---|
| [lo-programamos-por-vos](lo-programamos-por-vos/) | **Codex and Claude Code.** Reels de Aurelio basados en pruebas reales: análisis previo del recurso, prompt común, evidencia de resultados, escala Aurelio y diálogo con tiempos, cámara y voz sobre pantalla. |
| [brand-mascot](brand-mascot/) | **Codex only.** Creates a reusable brand mascot and consistent new poses from one canonical master, using Codex ImageGen plus local Python color correction, protected props, strict transparency, and five visual QA gates. |
| [business-ai-audit](business-ai-audit/) | Evidence-led business workflow discovery that produces a living roadmap of practical AI, automation, and process-improvement opportunities. |
| [fable-5-protocol](fable-5-protocol/) | Cost-aware quality protocol that raises cheaper Claude models (Haiku / Sonnet / Opus) toward Fable 5 discipline: answer structure, verification habits, and project/API instructions to cut spend without cutting rigor. |
| [hook-generator](hook-generator/) | Hooks for any content, from a topic in any format (text, image, PDF, link, transcript): one hook written per each of 10 psychological structures, plus an assessment of which ones actually fit that topic — where the number of recommendations is a result, not a quota. Text only, no dependencies. Answers in the language you ask in; written and calibrated for Rioplatense Spanish. |
| [youtube-thomas](youtube-thomas/) | **Codex with ImageGen for visual assets.** YouTube publication packs for La Casa de Aurelio: a thumbnail inspired by Thomas Berton, a complete copy-ready Spanish description with the Aurelio WhatsApp CTA, and three A/B titles. Replicated videos keep a faithful Spanish translation of the source title; original videos get original titles. Includes 16 visual references, original-photo extraction, centered typography and explicit foreground-layer checks. |
| [social-video-producer](social-video-producer/) | Short vertical video production (TikTok / Reels / Shorts, 1080×1920), segment-first so changing one hook never re-renders the rest: script to video with ElevenLabs TTS and HeyGen avatar openings/outro over a HyperFrames animated body, assembly from footage you already filmed, burned-in word-level subtitles for a finished video, licensed background music, approval gates, paid-provider protection, encode budget, and QA/verification gates. |
| [kieai-minimax-h3](kieai-minimax-h3/) | Short visual-effect clips (4–15 s) with MiniMax H3 on KIE.ai: technique selection from a bundled 136-entry [eyecannndy](https://eyecannndy.com) catalogue, the prompt clauses this model actually needs (framing, scale, anchors), image-to-video / reference-to-video / text-to-video, a credit estimate and confirmation gate before anything is submitted, polling and download, and automatic verification with an ffmpeg contact sheet against a six-point checklist. |
| [pdf-markitdown](pdf-markitdown/) | Routes every PDF through Microsoft's MarkItDown before the agent reads it, so pages stop entering the context as images: 86–98% fewer tokens on real documents. Ships a `PreToolUse` hook that converts and cancels the direct read (a skill alone fires too late), a local Tesseract OCR fallback for scans — no API key, nothing leaves the machine — and a per-file report of tokens before, after, and saved. |
| [post-for-me](post-for-me/) | Publishing to social networks with Post for Me, plus the setup of its MCP server. Publishing: media upload, account targeting, per-platform options, a confirmation gate before anything goes out, per-account results, and marking the delivery folder with its publication date. Setup: OS and path detection, safe config editing with backups and atomic writes, app-restart handling, read-only verification, uninstall, and a diagnostic reference. Never posts anything that was not asked for and confirmed. |
| [social-carousel-generator](social-carousel-generator/) | Instagram and TikTok carousels from URLs, PDFs, YouTube videos, text, or screenshots — multi-brand: each brand keeps its own editable preset (palette, fonts, CTA, caption) and an asset bank the agent picks from by context. Editable HTML source, programmatic visual QA, adaptation between platforms, and a drag-to-Drive delivery folder with PNGs + caption.txt + a vertical MP4 for YouTube Shorts, built from the same slides with instrumental background music. |
| [ai-automation-contracts](ai-automation-contracts/) | Ready-to-sign contracts, worded in the provider's favor, for selling AI automation projects: full turnkey implementation, an optional monthly maintenance retainer, and one-page work orders for return visits. Fixed policy on IP split, liability cap, tacit acceptance and a three-layer AI performance standard, an intake checklist that only asks for what's missing, and local `.docx` generation with a PDF check before delivery — no API keys. |
| [mercadolibre-publisher](mercadolibre-publisher/) | Publish, edit or manage a Mercado Libre listing end-to-end via the official REST API — the agent creates the developer app itself through the browser, handles the OAuth login with a local HTTPS server and an nip.io redirect trick, looks up the right category/attributes/location, uploads only photos the user actually owns, and builds + publishes the item. Stops only at the 4 steps no agent can do: the app-creation captcha, the Secret Key's 2FA, the OAuth "Autorizar" click, and confirming anything that publishes or costs money. |
| [video-animation-workflow](video-animation-workflow/) | Branded 15–30 second motion-graphics videos from audio, video, scripts, or topics, with persistent brand profiles, approval gates, HyperFrames source, semantic sound design, and intentional 16:9 and 9:16 layouts. |
| [motion-reel](motion-reel/) | **Codex and Claude Code.** Beat-synced product launch reels / showreels made entirely in code (`window.seek(t)` painted in headless Chromium, ffmpeg encode). Captures a product URL's real brand assets with Playwright, writes a style guide and shotlist and waits for an OK, then builds with closed-form springs, a synthesized score measured into a beat grid, synthesized UI SFX, optional Fish Audio voiceover, a scored self-critique loop (3+ rounds to 8+ on every criterion), and renders H.264 in 16:9, 1:1, 4:5 and 9:16. Ships brand presets (`presets/blank`, `presets/lukas-yt`) and the full chapter-by-chapter prompt set this pipeline is built from. |
| [lead-finder](lead-finder/) | Finds potential clients for an industry and city by scraping public sites with Scrapling, and completes missing contact data (email, WhatsApp, Instagram) on an existing list or Excel — Mercado Libre sellers included. Inspects each real page before scraping, never invents a contact (empty cell with a "not public" note instead), shows its sources before saving, and never sends or publishes anything. |
| [content-diario](content-diario/) | A daily menu of carousel and reel ideas built from a whitelist of technical sources (a Google Sheet, YouTube channels, Instagram reference accounts): news vs. theory, re-verification of older theory, strong news prioritised across both formats, a persistent backlog, and direct source links on every idea. A chosen carousel goes to social-carousel-generator; a chosen reel gets a ~40-second script and hook options. Runs from a 7 AM scheduled task or on demand; publishes nothing. |
| [reels-referentes](reels-referentes/) | Reference-reel research on Instagram: proposes the best-performing on-topic reels of whitelisted accounts with link and views, and for the one you approve extracts only the audio (cobalt.tools, `yt-dlp` fallback), transcribes it locally with faster-whisper, translates it to Spanish, and finds the resource the reel mentions. Every round starts from a fresh search; nothing is posted or shared. |
| [replykaro-automation](replykaro-automation/) | Creates the ReplyKaro "comment the word, get the resource by DM" automation with a follow gate (only followers receive it) for the next reel or an already-posted one, through ReplyKaro's MCP endpoint because its plain REST API drops the greeting, follow-gate texts and extra buttons. Fixed base template, per-reel resource message and link, free-plan limit handling. |
| [replykaro-automation-community](replykaro-automation-community/) | The same "comment the word, get the link by DM" automation for anyone's Instagram, with nothing tied to a specific account: walks a non-technical person from zero (professional Instagram, ReplyKaro sign-up, API key saved by a hidden-input `setup` so it never goes through the chat), interviews them about their business, resource, post, keyword, follow gate and tone, drafts every message, shows the full DM conversation for approval, then creates it and reads it back. Never deletes an automation the person didn't pick. Written in Spanish. |
| [resource-page](resource-page/) | Creates the web page for a reel's resource at `aurelioagency.com/blog/<slug>` — one per reel, unlisted and `noindex`, so only people who get the DM link reach it. Adds the entry (trilingual summary, resource link) to the agency site repo, pushes to `main`, waits until the page is online and swaps the resource link in the `dm-reply` for the page URL. Runs between the Drive upload and `replykaro-automation`. |
| [reel-pipeline](reel-pipeline/) | The whole reel workflow in order: `social-video-producer` (subtitles, cover, caption, delivery, Drive) → `resource-page` → `replykaro-automation` → `post-for-me` (LinkedIn, TikTok, YouTube Shorts; Instagram by hand). It only states the order; each skill still works on its own. Its README has one install prompt that installs all five together. |
| [motion-reel-ingest](motion-reel-ingest/) | Continuous AI-free Windows inbox watcher, mixed-take classification, approved renaming, shared SDR conversion and topic briefs for motion-reel. |
| [motion-reel-pipeline](motion-reel-pipeline/) | Same workflow as `reel-pipeline` with `motion-reel` (motion graphics, subtitles, cover, caption, delivery, Drive) in place of `social-video-producer`. |
| [web-builder](web-builder/) | Builds complete Next.js + Tailwind + Framer Motion websites with a non-generic design identity (Taste, Emil Kowalski animation skills, Impeccable, UI/UX Pro Max, 21st.dev components) and a hard-enforced 20-point legal/SEO/performance/accessibility checklist — privacy policy, terms, forced HTTPS, cookie banner, meta tags, sitemap/robots.txt, image optimization, contrast, responsive, custom 404, broken-link checks, validated anti-spam forms, analytics, single CTA — plus JSON-LD and ARIA. No deploy, no domain purchase, no Search Console. When the request also involves selling something, it activates its commerce module: login (Auth.js), Stripe payments, and secure signed-URL delivery of large digital files (courses, GB-sized downloads) — requires the user's own Stripe and object-storage (Cloudflare R2 / Backblaze B2) accounts and credentials, never created or handled in chat. |

## Quick start — one paste, fully automatic

Each skill's README has a ready-made install prompt: copy it, paste it into Claude Code, done. The agent fetches **only that skill** from this repo (sparse checkout), installs it permanently for all future chats, explains how to use it, and offers to start your first job right away.

**Motion Reel also supports Codex end to end.** Its [install prompt](motion-reel/README.md#installation) covers both agents; Claude Code keeps its Sonnet/Opus rules, while Codex chooses its own models and execution strategy.

For example, for [social-video-producer](social-video-producer/README.md):

```text
Install the social-video-producer skill from https://github.com/aurelioagency/skills :
1. Run: git clone --filter=blob:none --sparse https://github.com/aurelioagency/skills.git into a temporary folder.
2. Inside it, run: git sparse-checkout set social-video-producer
3. Copy the social-video-producer/ folder into ~/.claude/skills/social-video-producer/
4. Delete the temporary clone and confirm the skill loads.
5. Check the skill's requirements (see its README) and install anything missing
   (ask me to approve each install command).
6. Explain how to use the skill, tell me where its files ended up on my machine,
   and ask me if we start my first job now.
```

The generic pattern for any skill in the table above is the same with `<skill-name>` swapped in. Installing one skill never touches other skills you already have. Each skill's prompt template (e.g. [PROMPT-template.md](social-video-producer/PROMPT-template.md)) also self-installs its skill if it is missing, so you can simply fill in the placeholders and paste it as your first message.

## Manual installation

Clone the repo and install the skill you want with the bundled installer:

```powershell
git clone https://github.com/aurelioagency/skills.git
cd skills
node install-skills.mjs <skill-name>          # ~/.claude/skills/ (Claude Code)
node install-skills.mjs <skill-name> --codex  # ~/.codex/skills/ (Codex)
```

Run it with no arguments to list the available skills. Any other harness: point it at the skill's `SKILL.md`. Each skill's own README documents its requirements and usage.

## License

MIT — see [LICENSE](LICENSE) — except where a skill folder contains its own
license. `video-animation-workflow` is free for noncommercial use under its
folder-level [PolyForm Noncommercial License 1.0.0](video-animation-workflow/LICENSE).
Bundled third-party resources retain their own licenses.
