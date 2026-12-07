# OUT Sovereign Object Vault (`out-rustfs`) Modifications

This repository is derived from upstream [RustFS](https://github.com/rustfs/rustfs) under the Apache License 2.0 (`LICENSE`).

## Institutional Modifications (The Open University of Tanzania — IEMT)

1. **OUT Console Branding (`branding/apply_out_branding.py`, `branding/out-logo.png`)**:
   - Applies Open University of Tanzania (OUT) visual identity (`#013BA6` navy, `#228DDD` secondary blue, `#F4ED2D` gold accent, institutional header banner, and updated document metadata) onto the embedded management console assets.
2. **Declarative Sovereign Bucket Bootstrap (`bootstrap/`)**:
   - Pre-configures private S3 buckets for the unified OUT learning ecosystem:
     - `out-media-raw` (raw instructional video uploads)
     - `out-media-hls` (FFmpeg adaptive HLS `.m3u8` / `.ts` streaming segments)
     - `out-moodle-objects` (OUT Moodle `tool_objectfs` shared content vault)
     - `out-backups` (versioned database and platform backup archives)
   - Enforces strict `public-access-block.json` on all buckets so private educational content is served exclusively via signed URLs or internal Docker bridge requests.
3. **Sovereign Container Packaging (`Dockerfile.out`, `.github/workflows/out-ghcr-publish.yml`)**:
   - Builds non-root (`10001:10001`) multi-stage images targeting `ghcr.io/wolinet-renatus/out-rustfs` directly from this repository.
