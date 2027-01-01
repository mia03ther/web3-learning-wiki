"""Keep the HTML and its local styles and scripts in sync on GitHub Pages."""

from hashlib import sha256
from pathlib import Path


def on_env(env, *, config, files):
    docs = Path(config.docs_dir)
    # The cover is only used on the two landing pages. Ship its layout with
    # the markup, so an old or missing stylesheet cannot resize the artwork.
    env.globals["landing_css"] = (docs / "assets/stylesheets/home.css").read_text(encoding="utf-8")

    # An HTML refresh does not invalidate previously cached CSS/JS URLs.
    # Recompute on every build, including repeated locale and preview builds.
    for assets in (config.extra_css, config.extra_javascript):
        for i, url in enumerate(assets):
            if not isinstance(url, str) or not url.startswith("assets/"):
                continue
            path = url.partition("?v=")[0]
            if "?" in path or "#" in path:
                continue
            version = sha256((docs / path).read_bytes()).hexdigest()[:12]
            assets[i] = f"{path}?v={version}"
    return env
