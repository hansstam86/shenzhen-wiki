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

## Adding photos
📷 **Your own photo is the best photo.** Huaqiangbei changes every few months; a fresh picture of a market entrance, floor directory or exit is gold. Photos must be yours (or clearly free: public domain, CC0, CC BY or CC BY-SA, e.g. from Wikimedia Commons), and you release yours as **CC BY-SA 4.0** (or CC BY / CC0). No photos where a stranger is the subject (crowds in the background are fine). No stock photos, no Google/Baidu/Dianping/travel-blog images.

Easy way: open a [GitHub issue](https://github.com/hansstam86/shenzhen-wiki/issues/new) with the photo attached, the page it belongs to, your name for the credit and the words "CC BY-SA 4.0". A maintainer adds it.

Pull-request way:
1. `python3 tools/own.py photo.jpg --dir <page-slug> --name <page-slug>-<what> --author "Your Name"` resizes the photo (max 1600 px wide, plus a 600 px thumbnail into `assets/img/<page-slug>/`) and adds the credit to `_data/images.yml`. (Or do the same by hand: JPEG, max 1600 px, add an entry keyed by filename.)
2. In the page's front matter set `image: "<name>.jpg"` and `image_alt: "what you see"` (the hero picture), or inside the text add `{% include figure.html file="<name>.jpg" caption="What it shows (date)" %}`.
3. Open a pull request. Every photo shows its credit automatically and appears on the [image credits page](https://hansstam86.github.io/shenzhen-wiki/about/image-credits/).

Pages that still want a photo contain `<!-- HANS: photo wanted -->` in the Markdown.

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
- **Photos:** only if you took them or they are clearly licensed (public domain, CC0, CC BY, CC BY-SA, e.g. Wikimedia Commons). Credit them. No hotlinking. See [Adding photos](#adding-photos).
- **Tone:** affectionate, practical, a little funny. Write like a local friend, not a tourist board. Neutral and respectful about China. No politics.
- Update `last_checked` when you re-verify something.

## Wanted pages
See the [wanted list](https://hansstam86.github.io/shenzhen-wiki/wanted/).

## Licence
By contributing you agree your text is released under CC BY-NC-SA 4.0 and code under MIT.
