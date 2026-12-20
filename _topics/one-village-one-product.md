---
layout: "topic"
title: "One village, one product"
title_zh: "一村一品"
summary: "Shenzhen is full of places where a whole village, street or market does one thing: painting, gold, glasses, women's wear, phones. Here is the pattern, and nine places that show it."
status: "basic"
last_checked: "2026-12-20"
sources: [{"title": "Dafen (this wiki)", "url": "https://hansstam86.github.io/shenzhen-wiki/districts/dafen/"}, {"title": "People's Daily: Shuibei, China's jewelry capital (Dec 2024)", "url": "https://en.people.cn/n3/2024/1205/c90000-20250581.html"}, {"title": "Wikipedia: Dafen Village", "url": "https://en.wikipedia.org/wiki/Dafen_Village"}]
image: "dafen-aerial-2012.jpg"
image_alt: "Dafen's dense village blocks seen from above"
image_caption: "Dafen's village blocks from above (2012)."
---

Huaqiangbei is the famous example, but it is not an exception. All over Shenzhen you find a **village, street or mall that does one thing**, with hundreds or thousands of small firms sitting next to each other. The details differ. The pattern is the same, and it is worth recognising because it is how Shenzhen makes things.

The label "一村一品" (*yī cūn yī pǐn*, "one village, one product") is a general Chinese phrase for local specialisation. We use it here loosely, as a way to group these places. It is not an official list.

## The pattern, in five steps
1. **A seed.** One person or a few firms start something, often in a cheap urban village. In Dafen it was a Hong Kong painter and his apprentices around 1989; in Shuibei and Henggang, Hong Kong businesses moving production across the border in the 1980s and 90s. See the pages for the sourcing.
2. **Neighbours copy, and split the work.** Rents are low, so every specialist can open a stall next door: the canvas seller, the frame maker, the courier. Dafen painters famously divide work so one does skies and another sunflowers.
3. **A market grows around it.** Wholesale malls, certificate labs, forwarders and mini-programs for price quotes appear. Buyers come to the place because everything is within walking distance.
4. **Success brings pressure.** Rents rise, demand swings (Dafen after 2008; Henggang's glasses after its mid-2000s peak), and the village gets redeveloped or rebranded.
5. **The cluster moves up, or fades.** Some turn to original design and brands (Dafen, Dalang's women's-wear houses), some become heritage or creative districts (Nantou, OCT Loft), some are cleared (Baishizhou).

## The places
{% assign feats = site.places | where: "feature", true | sort: "name_en" %}
- **[Dafen](../../districts/dafen/) 大芬:** hand-painted oil paintings. Painting is an assembly line.
{% for p in feats %}- **[{{ p.name_en }}]({{ p.url | relative_url }}) {{ p.name_zh }}:** {{ p.feature_hook }}
{% endfor %}
Not every place here is a product cluster. Some are heritage or "what happens to old Shenzhen" stories ([Nantou](../../places/nantou-ancient-city/), [Hubei](../../places/hubei-old-village/), [Baishizhou](../../places/baishizhou/), [Chung Ying Street](../../places/chung-ying-street/)), but they explain where the clusters come from: the urban villages and the border.

## Why a hardware person should care
- **Walkable supply chains.** The speed of Shenzhen comes from putting every step within a short ride. That is true for glasses and gowns as for PCBs. See [Huaqiangbei](../../districts/huaqiangbei/).
- **Division of labour is the product.** The more finely work is split, the faster and cheaper each step gets, and the more fragile the cluster is when demand changes.
- **Copy first, design later.** Several clusters started by copying and moved to their own designs. That is a path worth knowing about before judging a supplier.
- **The cluster is a unit of sourcing.** Ask not only "who is the factory" but "where is the cluster", because the second supplier is usually next door.

<!-- HANS: which other Shenzhen or Guangdong clusters do you use that readers should know about (toys, LED, watches, batteries, Chaozhou/Shantou)? -->
