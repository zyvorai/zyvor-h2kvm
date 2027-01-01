# Social assets

| File | What it is |
|---|---|
| `h2kvm-social-preview.png` / `.html` | 1280x640 card: website social card and GitHub Social preview |
| `h2kvm-flow.svg` | Pipeline diagram (light, with a `prefers-color-scheme: dark` rule built in) |
| `migration-path-dark.html` / `.jpg` | VMware to Kairon or Machina path card, rendered by `build-hero-dark.sh` |
| `h2kvm-vsphere-path.jpg` | Unchanged image used elsewhere |

## Palette

Apple-style blue and white. Light: `#ffffff` / `#f5f5f7`, ink `#1d1d1f`, secondary `#6e6e73`, hairline `#d2d2d7`,
blue `#0071e3` to `#2997ff`. Dark: `#000` / `#0b0b0f`, text `#f5f5f7`, cards `#1c1c1e`, blue `#0a84ff` to `#5eb0ff`.
Orange (`#ff6a2a`) appears once per image, as a small dot, and nowhere else. Fonts: Helvetica Neue and Menlo.

## GitHub Social preview

The repository's Social preview image (shown when the repo URL is shared) is not settable through the API. Upload
`docs/social/h2kvm-social-preview.png` by hand under Settings, Social preview.

To re-render it (macOS, from the repository root):

```bash
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --hide-scrollbars \
  --force-device-scale-factor=1 --window-size=1280,640 \
  --screenshot="$PWD/docs/social/h2kvm-social-preview.png" "file://$PWD/docs/social/h2kvm-social-preview.html"
```

Copy follows the project README. The licence line reads "Zyvor Production Licence"; see `LICENSE`.
