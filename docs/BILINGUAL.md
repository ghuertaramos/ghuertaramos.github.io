# English and Spanish content

English URLs are unchanged. Spanish equivalents use `/es/` plus the original route. Spanish publication views
normalize unusual extensionless or `.md` routes to directory URLs; English URLs
retain their exact spelling.
The masthead EN/ES switch links to the corresponding page. If a future item has no
Spanish page, ES links to its Spanish collection archive (or the Spanish homepage).
Both languages use the same CSS, images, PDFs, publication records and citations.

## Adding a publication

Add one front-matter file under `_publications/` as before. Keep the title, authors,
venue, citation, DOI and asset paths in their original form. Include `date`, `year`
and a unique `permalink`. The existing archive displays the last five years;
`selected` controls ordering, not visibility. The CV lists the complete collection.

Spanish summaries are optional. Add `excerpt_es: "Resumen en espaÃ±ol"` to that same
record; when absent or empty, the Spanish archive uses the English `excerpt`.
No second publication upload is required. Optional `content_es` is supported by
Spanish publication detail views. Existing Spanish detail pages are small pointers,
not duplicate records. For a new detail view, add `_pages/es/publication-SLUG.md`:

```yaml
---
layout: publication-es
title: PublicaciÃ³n
permalink: /es/publication/YOUR-EXISTING-SLUG/
lang: es
translation_of: /publication/YOUR-EXISTING-SLUG/
author_profile: true
---
```

The exact original permalink (including its trailing slash or extension) must match
`translation_of`; the Spanish permalink should end with `/`. Never add a second record to `_publications/` for a translation.

## Pages, projects and posts

Spanish page content lives in `_pages/es/`, with `lang: es`, a unique `/es/` permalink
and `translation_of` pointing at its English URL. These files are ordinary pages,
so translations do not duplicate posts in feeds, tag counts or collections.
Translate prose when desired; reuse image and download paths. New content without
a translation remains available through the Spanish archives with English fallback.
The publication, project and post archive implementations are shared includes.
UI labels are in `_data/i18n.yml` and `_data/ui-text.yml`; menus in
`_data/navigation.yml`. Tags, scientific names, citations and embedded third-party
posts are not translated. Three legacy theme demonstration pages explicitly retain
English examples; the privacy page is a faithful translation of existing wording.

## Validation

Run `bundle install`, `bundle exec jekyll build --safe`, then
`python3 scripts/check_bilingual.py`. The PR workflow also removes one Spanish
summary and adds an English-only publication without a Spanish detail page to
exercise fallback, then rebuilds under `/preview` to check base paths.
The link checker fails for missing new Spanish routes, language switches or shared
assets. It reports pre-existing broken English links separately so legacy examples
do not obscure regressions.
