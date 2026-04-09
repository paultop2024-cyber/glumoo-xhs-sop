# Glumoo XHS SOP Skill

Portable Glumoo Xiaohongshu SOP for OpenClaw.

This repository packages the Glumoo XHS workflow as a reusable skill, including the OpenClaw skill contract, the main runner, the worker-side factory/post scripts, portable config templates, migration notes, and reference product images.

## What it does
- Generates Xiaohongshu copy plus image prompts
- Produces review-ready image sets from real SKU reference images
- Supports `review-only` and `publish` separation
- Rotates themes, SKU selection, and content type
- Carries Malaysia-focused premium pet-lifestyle positioning
- Writes markdown reports for downstream review and delivery

## Current scope
- Xiaohongshu image-post workflow
- Review-pack generation first, publishing second
- OpenClaw skill + worker-bundle setup
- No real keys, login state, or private runtime config included

## Repository layout
- `SKILL.md` — skill contract and usage guidance
- `scripts/run_xhs_sop.py` — main portable runner
- `worker/glumoo_factory_v4.6.1_FESTIVAL_FINAL.py` — content factory
- `worker/xhs_auto_post.sh` — publish helper template
- `config/themes.json` — theme and rotation config
- `.env.example` — environment template
- `references/CONFIG.md` — paths, env vars, and runtime assumptions
- `references/MIGRATION.md` — migration checklist for another OpenClaw host
- `references/PET_SCENE_PERSONA_SOP.md` — visual/persona rules
- `assets/ref_images/` — reference SKU images

## Quick start
1. Put this folder under your OpenClaw workspace or clone it anywhere you manage skills.
2. Copy `.env.example` to your own local env file and fill in your keys and paths.
3. Ensure Python 3 is available and install `requests`.
4. Place the worker scripts into the worker bundle path expected by your OpenClaw host.
5. Run:

```bash
python3 scripts/run_xhs_sop.py --auto-theme --auto-sku --auto-content-type --review-only
```

## Guardrails
- Never commit real API keys, local `.env`, login state, or review outputs
- Keep SKU visuals and copy aligned in the same run
- Keep Malaysian lifestyle and language cues consistent
- Avoid medical, cure, or guarantee claims
- Treat `review-only` output as human-review material, not auto-publish approval

## Notes
- This repository is intentionally public with workflow logic preserved.
- Sensitive values are not included.
- You should adapt paths and provider settings for your own environment.
