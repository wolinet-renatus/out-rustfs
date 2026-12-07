#!/usr/bin/env python3
"""Apply Open University of Tanzania (OUT) branding to the static RustFS console export."""

from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parent.parent
STATIC_DIR = ROOT / "rustfs" / "static"
BRANDING_DIR = ROOT / "branding"

OUT_HEAD_INJECT = """<style id="out-vault-theme">
:root {
  --out-navy: #013BA6;
  --out-sky: #228DDD;
  --out-gold: #F4ED2D;
}
.out-vault-topbar {
  background: linear-gradient(90deg, #013BA6 0%, #228DDD 100%);
  color: #ffffff;
  font-family: system-ui, -apple-system, Segoe UI, Roboto, sans-serif;
  font-size: 12px;
  font-weight: 600;
  padding: 5px 16px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  border-bottom: 2px solid #F4ED2D;
  letter-spacing: 0.02em;
}
.out-vault-topbar .out-vault-brand {
  display: inline-flex;
  align-items: center;
  gap: 8px;
}
.out-vault-topbar img {
  height: 20px;
  width: auto;
  border-radius: 3px;
  background: #ffffff;
  padding: 1px 4px;
}
</style>
<script id="out-vault-brand-script">
(function () {
  function applyOutBranding() {
    if (document.title === 'RustFS' || document.title.indexOf('RustFS') !== -1) {
      document.title = document.title.replace(/RustFS/g, 'OUT Sovereign Object Vault');
    }
    if (!document.getElementById('out-vault-topbar') && document.body) {
      var bar = document.createElement('div');
      bar.id = 'out-vault-topbar';
      bar.className = 'out-vault-topbar';
      var prefix = window.location.pathname.indexOf('/rustfs/console') !== -1 ? '/rustfs/console' : '';
      bar.innerHTML = '<span class="out-vault-brand"><img src="' + prefix + '/out-logo.png" alt="OUT" onerror="this.style.display=\\'none\\'"/><span>The Open University of Tanzania (OUT) — IEMT Sovereign S3 Vault</span></span><span style="opacity:0.9;">Powered by OUT RustFS</span>';
      document.body.insertBefore(bar, document.body.firstChild);
    }
  }
  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', applyOutBranding);
  } else {
    applyOutBranding();
  }
})();
</script></head>"""


def main() -> None:
    if not STATIC_DIR.exists():
        print(f"Static console directory not found: {STATIC_DIR}")
        return

    logo_src = BRANDING_DIR / "out-logo.png"
    if logo_src.exists():
        for dest in [
            STATIC_DIR / "out-logo.png",
            STATIC_DIR / "rustfs" / "console" / "out-logo.png",
        ]:
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(logo_src, dest)

    updated = 0
    for html_file in STATIC_DIR.rglob("*.html"):
        raw = html_file.read_text(encoding="utf-8", errors="ignore")
        new = raw.replace("<title>RustFS</title>", "<title>OUT Sovereign Object Vault</title>")
        new = new.replace(
            "RustFS is a distributed file system written in Rust.",
            "Open University of Tanzania (OUT) IEMT Sovereign S3 Media & Archival Vault.",
        )
        if 'id="out-vault-theme"' not in new and "</head>" in new:
            new = new.replace("</head>", OUT_HEAD_INJECT, 1)
        if new != raw:
            html_file.write_text(new, encoding="utf-8")
            updated += 1

    print(f"Applied OUT Vault branding to {updated} console HTML files.")


if __name__ == "__main__":
    main()
