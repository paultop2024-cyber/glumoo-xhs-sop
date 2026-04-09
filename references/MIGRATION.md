# Migration Checklist

## Move to another OpenClaw host
1. Clone this repository to the target machine.
2. Copy `.env.example` into your own local env file and fill in keys and paths.
3. Place the worker files into the target worker bundle:
   - `worker/glumoo_factory_v4.6.1_FESTIVAL_FINAL.py`
   - `worker/xhs_auto_post.sh`
4. Make sure your image generator dependency exists at:
   - `$XHS_WORKSPACE_WORKER/bundles/_unpacked/xhs_glumoo_pipeline/skills/nano-banana-pro/scripts/generate_image.py`
5. Copy the SKU reference images into `XHS_REF_DIR`.
6. Run a `--review-only` smoke test before enabling any publish flow.

## Review-only success criteria
- Generates a valid title
- Generates body copy
- Generates image prompts
- Produces review images
- Writes a markdown report

## Publish enablement
- Publishing is intentionally separated from generation.
- To enable publish flow, you still need your own Xiaohongshu MCP setup, runtime config, and login state on the target host.
