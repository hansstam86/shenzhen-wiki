# How to contribute

Anyone can edit. You need a free GitHub account. You don't need to know Git.

## Fix or extend a page
1. Open the page on the site and click **✏️ Edit this page**.
2. GitHub opens the file. Edit the text (Markdown). Click **Commit changes → Propose changes**.
3. GitHub opens a pull request for you. Done. A maintainer will merge it.

## Add a place
1. Copy [`templates/place.md`](templates/place.md).
2. Save it as `_places/<short-name>.md` (lowercase, dashes). On GitHub: *Add file → Create new file*, type `_places/your-place.md`.
3. Fill in the front matter and a few honest lines. Open a pull request.

### Front matter fields
`name_en`, `name_zh` (汉字), `pinyin`, `district` (e.g. `huaqiangbei`), `type` (market, mall, tower, street, metro, hotel, hostel, food, lost), `lat`, `lon`, `coords` (`osm`, `approx` or `none`), `floors`, `opened` (only if sourced), `what_to_buy`, `metro` (nearest station + exit), `hours` (only if sourced), `tags`, `sources` (list of title + url), `last_checked` (YYYY-MM-DD), and `status` (`stub`, `basic` or `good`).

## Add a phrase to the phrasebook
Phrases live in `_data/phrasebook/*.yml` (components, tools, sealing, getting-around). Each section has `phrases:` entries like:

```yaml
- {group: "Specs 详情", en: "tolerance", zh: "容差", py: "róng chà", note: ""}
```
Add yours under the right section (or a new section with `id`, `en`, `zh`, `py`), with pinyin tone marks and a note if the term is slang or regional. Send a pull request. Phrases adapted from bunnie's guide keep their credit; new ones are yours (CC BY-NC-SA 4.0).

## Rules
- **Only write what you know or can source.** If unsure, write "unverified" or leave it out. A short true page beats a long made-up one.
- **Never invent** shop names, floor numbers, hours or dates.
- **Always give Chinese names** (汉字 + pinyin).
- **No private individuals.** Businesses and public places only. No phone numbers of people.
- **No ads, no affiliate links.** Link your sources.
- **Photos:** only if you took them or they are clearly licensed (Wikimedia Commons CC). Credit them. No hotlinking.
- **Tone:** affectionate, practical, a little funny. Write like a local friend, not a tourist board. Neutral and respectful about China. No politics.
- Update `last_checked` when you re-verify something.

## Wanted pages
See the [wanted list](https://hansstam86.github.io/shenzhen-wiki/wanted/).

## Licence
By contributing you agree your text is released under CC BY-NC-SA 4.0 and code under MIT.
