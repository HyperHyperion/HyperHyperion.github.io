# Website details

## Files

| Path | Contents |
| --- | --- |
| `docs/` | Documentation pages, in Markdown |
| `docs/notices/` | Status notices that the pages include |
| `docs/SUMMARY.md` | Sidebar of the documentation |
| `site/` | Home page |
| `site/assets/colors.css` | Neutral background, text and border colors, which replace the green ones of the brand |
| `site/brand/` | Copy of the styles, fonts, icons and logos from the [brand repository](https://github.com/HyperHyperion/brand). Do not edit this copy. |
| `theme/` | Layout of the documentation pages |
| `tools/manifest.toml` | List of the Hyperion documents and their pages |
| `tools/import_upstream.py` | Converts the Hyperion documents to Markdown |
| `tools/check_site.py` | Finds links that do not work and lost text |

## Build the site

1. Install [mdBook](https://rust-lang.github.io/mdBook/) 0.5.4: `cargo install mdbook --version 0.5.4 --locked`
2. Build the site: `tools/build.sh`
3. Open `build/index.html`. To use the search, start a server: `python3 -m http.server --directory build`

## Check the site

```console
pip install -r tools/requirements.txt
python3 tools/check_site.py
```

## Edit a page

Two types of page are in `docs/`:

- Pages in `docs/project/`, except `coverage.md`, and `docs/index.md` are written for this site. Edit them directly.
- All other pages come from Hyperion. `import_upstream.py` replaces them, so do not edit them. Change the converter or the manifest.

When HyperHyperion gets a feature that is different from Hyperion, write a new page. Then move the Hyperion page to the `[omitted]` table of the manifest.

## Change the status of a page

The `stage` value in `tools/manifest.toml` selects the notice. Stage 0 is background. When a stage is complete, change its notice in `docs/notices/`, `docs/project/status.md` and the home page.

## Get new Hyperion documents

1. Install [pandoc](https://pandoc.org/) 3.1.3.
2. Clone Hyperion, and check out the new commit.
3. Write the commit in `tools/manifest.toml`.
4. Convert the documents: `python3 tools/import_upstream.py PATH_TO_HYPERION`
5. If there are new pages, add them to `docs/SUMMARY.md`.
6. Build the site, then compare the text: `python3 tools/check_site.py PATH_TO_HYPERION`

## CI

A pull request builds the site and checks the links, only when a site file changes. A merge to `main` also compares the text with Hyperion, then puts the site online. The `Source` in the Pages settings of the repository must be `GitHub Actions`.
