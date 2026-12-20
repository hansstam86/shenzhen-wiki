# Shenzhen Wiki 深圳维基

A small, local, weird, human city wiki for Shenzhen, starting with **Huaqiangbei (华强北)**. Inspired by DavisWiki and the Weird Gloop post [*I think city wikis could make the internet kinda fun again*](https://weirdgloop.org/blog/i-think-city-wikis-could-make-the-internet-kinda-fun-again).

**Live:** https://justgotochina.com/wiki/ (built from this repo by a GitHub Action on every push to `main`; the old github.io URL redirects)

For makers, founders and sourcing people. Every place has Chinese names (汉字 + pinyin) so you can show it to a taxi driver. We only write what we can source; uncertain things are marked *unverified*.

## Edit it
Every page has a **✏️ Edit this page** link. GitHub opens a pull request for you. See [CONTRIBUTING.md](CONTRIBUTING.md).

## How it's built
Plain Jekyll, built natively by GitHub Pages (no Actions, no plugins). One Markdown file per page.

- `_places/` buildings, markets, stations, hotels…
- `_topics/` guides and lore
- `_districts/` two levels: the 10 official districts (`level: district`) + neighbourhoods (`level: neighbourhood`, `parent:` = district slug)
- `_data/wanted.yml` the wanted-pages list
- `map/` Leaflet map over OpenStreetMap, generated from the places' `lat`/`lon`
- `templates/place.md` copy this to add a place

Local preview (optional): `bundle exec jekyll serve --baseurl /wiki`.

## Related
[hqb-routes](https://hansstam86.github.io/hqb-routes/) — a walking-route builder for Huaqiangbei.

## Licence
Content: [CC BY-NC-SA 4.0](LICENSE) (non-commercial, share-alike; see below). Code (layouts, CSS, JS): MIT, see [LICENSE-CODE](LICENSE-CODE). Map data © OpenStreetMap contributors (ODbL).

**Why NC?** The wiki includes material adapted from Andrew “bunnie” Huang’s *The Essential Guide to Electronics in Shenzhen* (2016, CC BY-NC-SA 4.0). ShareAlike means the derived content must carry the same licence, so the wiki’s content is non-commercial: no ads, no selling it. Pages using that material carry a credit box. See [bunnie’s guide](https://justgotochina.com/wiki/about/bunnie/).

Started by Hans Stam (20 years in Shenzhen).
