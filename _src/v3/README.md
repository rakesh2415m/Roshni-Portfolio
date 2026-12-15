# v3 source

The live site (`/index.html`) is built from these files. Edit here, then rebuild.

- `src.html`: the page: markup, styles and script, with two placeholders (`/*@@IMG@@*/{}` and `/*@@B64@@*/`).
- `img.json`: every project image as a data URI, keyed like `SD.bus` or `BV.letterhead`.
- `Shaik-Roshini-Resume.pdf`: the résumé the download button hands out.
- `build.py`: fills the placeholders with the images the page uses and the PDF, and writes `/index.html`.

```
python3 _src/v3/build.py
```

`sadolin.mp4` at the repo root is the Sadolin film the Sadolin case study plays.
This folder is listed in `/.vercelignore`, so Vercel does not publish it.
