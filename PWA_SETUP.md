# Making Cosmic Guidance Installable ("Add to Home Screen")

Streamlit is server-rendered and doesn't give app code any way to edit the
page's `<head>` — so there's no single `st.something()` call that makes this
work. Here are your real options, from quickest to most robust.

## What "installable" actually requires

A browser will offer "Add to Home Screen" / "Install app" once a page serves:
1. A **web app manifest** (`static/manifest.json` — already included)
2. A registered **service worker** (`static/service-worker.js` — already included)
3. **Icons** at the sizes listed in the manifest (192×192 and 512×512 PNGs)
4. On iOS Safari specifically, some **Apple-specific `<meta>` tags** instead
   of (in addition to) the manifest

## Option A — Patch Streamlit's index.html (fastest to try)

Streamlit serves one static `index.html` from inside its own installed
package. `scripts/inject_pwa.py` finds that file and inserts the manifest
link, Apple meta tags, and service worker registration for you.

```bash
pip install -r requirements.txt
python scripts/inject_pwa.py
streamlit run app.py --server.enableStaticServing true
```

The `--server.enableStaticServing true` flag (or the equivalent line in
`.streamlit/config.toml`) tells Streamlit to actually serve files from your
project's `static/` folder at `/static/...`, which is where the manifest,
service worker, and icons need to live.

**Tradeoffs:** this edits a file inside your Python environment, not your
project, so it needs to be re-run after every `streamlit` upgrade or fresh
`pip install` (e.g. as part of your deploy script or a `postinstall` step).
It's fine for a single-server deployment; it will not survive being
redeployed from a clean Docker image unless the script runs during the
image build.

## Option B — Reverse proxy injection (recommended for production)

Put nginx, Caddy, or Cloudflare in front of your Streamlit server and have
it inject the same tags into the HTML response, and serve `manifest.json` /
`service-worker.js` directly (bypassing Streamlit entirely for those two
files). This is the more common pattern for production Streamlit PWAs
because it survives redeploys and doesn't touch the Python package.

Example with nginx's `sub_filter`:

```nginx
location / {
    proxy_pass http://127.0.0.1:8501;
    sub_filter '</head>' '<link rel="manifest" href="/static/manifest.json"><script>if("serviceWorker" in navigator){navigator.serviceWorker.register("/static/service-worker.js");}</script></head>';
    sub_filter_once on;
}

location /static/ {
    alias /path/to/cosmic_guidance/static/;
}
```

## Option C — Deploy on Streamlit Community Cloud

If you deploy via Streamlit Community Cloud rather than your own server, you
won't have shell access to run `inject_pwa.py` against the live environment,
and you can't configure an nginx layer in front of it. In that case, Option
B via a separate lightweight proxy (or moving to a host where you control
the server, like a small VPS with Docker) is the practical path if PWA
install is a hard requirement.

## Icons

Add two PNG files before testing installability:
- `static/icons/icon-192.png` (192×192px)
- `static/icons/icon-512.png` (512×512px)

Use your Cosmic Guidance logo, ideally on a solid `#0F1030` (midnight)
background so it reads clearly as a home-screen icon, with a bit of padding
so it isn't cropped by Android's "maskable" icon safe zone.

## Verifying it worked

- **Android/Chrome:** open the deployed URL, check DevTools → Application →
  Manifest for errors, then look for the "Install app" icon in the address
  bar.
- **iOS/Safari:** open the URL, tap Share → "Add to Home Screen". iOS uses
  the Apple meta tags from Option A/B rather than the manifest for this
  prompt.
