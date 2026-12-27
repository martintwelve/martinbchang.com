# metamorphosis-build

How the site in `../metamorphosis/` was generated on 27 December 2026.

- `orig/` — the pages as they were before the Twelve Holdings redesign (the prose,
  the notes and the table of contents are lifted from here unchanged).
- `figures.py` — the eleven inline-SVG figures. No chart library; the colours and
  type come from the site's own `style.css`, so the charts restyle with the site.
- `build.py` — re-wraps `orig/` in the new shell and drops each figure into the
  argument at the right paragraph. Writes straight into `../metamorphosis/`.

```
python3 build.py
```

This folder is **not** part of the website and must not be uploaded to GitHub.
After the rebuild the HTML in `../metamorphosis/` is the source of truth again —
edit it directly. Only come back here to change a figure.
