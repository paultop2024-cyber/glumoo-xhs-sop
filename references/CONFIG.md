# Config Notes

## Required environment
- `XHS_WORKSPACE_WORKER`
  - Default: `~/.openclaw/workspace-worker-xhs`
- `XHS_DAILY_OUT_BASE`
  - Default: `~/Glumoo/02_每日内容生成`
- `XHS_REF_DIR`
  - Default: `~/Glumoo/产品资料/产品照/三款产品`

## Optional environment
- `XHS_FEISHU_OUTBOX_BASE`
  - Default: `~/.openclaw/media/outbox/xhs-glumoo-sop`
- `XHS_TEXT_API_KEY`
- `XHS_TEXT_BASE_URL`
- `XHS_TEXT_MODEL`
- `XHS_IMAGE_API_KEY`
- `XHS_IMAGE_BASE_URL`
- `XHS_IMAGE_MODEL`
- `XHS_IMAGE_ASPECT_RATIO`

## Worker-side expected layout

```text
$XHS_WORKSPACE_WORKER/
  bundles/_unpacked/xhs_glumoo_pipeline/
    glumoo_factory_v4.6.1_FESTIVAL_FINAL.py
    xhs_auto_post.sh
    skills/nano-banana-pro/scripts/generate_image.py
  reports/
  media_out/
```

## Runtime notes
- `scripts/run_xhs_sop.py` is the orchestrator used from the skill side.
- `worker/glumoo_factory_v4.6.1_FESTIVAL_FINAL.py` is called by the runner to generate title, copy, and image prompts.
- `worker/xhs_auto_post.sh` is a template helper for publish flow and should be adapted to your own MCP/runtime wiring.
- The repository is published without private runtime state such as OpenClaw config, mcporter secrets, Xiaohongshu login state, or generated business outputs.
