# workthe.space

The WorkTheSpace website: a static site served by GitHub Pages.

- `index.html`: home page. Styles in `assets/site.css`.
- `skin/index.html`: WTS Skin 1.0 page. Edit it here directly. (It was first generated from `site/` in the WTS Skin repo, which is no longer up to date, so don't rebuild it from there.)
- `skin/version.json`: the released version. The skin (1.0.3 and later) reads it on FM's main menu and tells players when a newer one is out. Never edit it: `.github/workflows/skin-version.yml` writes it from the version on the skin page after every push. Upload the new download before the page's version changes on `main`, because that is when players are told.
- `assets/`: logos and brand art; `assets/skin/`: skin screenshots.

Follower figures on the home page are set by hand in `index.html` (search for "Follower figures").
