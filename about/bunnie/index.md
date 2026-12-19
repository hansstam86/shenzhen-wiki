---
layout: default
title: Thanks to bunnie
bunnie: true
bunnie_changes: "this page describes the guide; the wiki's own pages carry their own change notes"
---
<h1>Thanks to bunnie, and how this wiki uses his guide</h1>

In December 2019 Andrew “bunnie” Huang released the web edition of ***The Essential Guide to Electronics in Shenzhen*** (first published 2016) under a Creative Commons licence, and invited derivative works and updated maps. This wiki takes him up on that. **We are not affiliated with him, and he has not endorsed this wiki or our changes.** Mistakes in the adaptation are ours.

- **The guide:** [free PDF (web edition)](https://bunniefoo.com/bunnie/essential/essential-guide-shenzhen-web.pdf) · [blog post announcing it](https://www.bunniestudios.com/blog/2019/essential-guide-to-shenzhen-web-edition/)
- **Buying a printed edition:** the original Crowd Supply edition ([project page](https://crowdsupply.com/sutajio-kosagi/the-essential-guide-to-electronics-in-shenzhen)) had sold out when the web edition was released (per the blog post as reported by secondary coverage). A **separate, updated edition**, [The New Essential Guide to Electronics in Shenzhen](https://crowdsupply.com/machinery-enchantress/the-new-essential-guide-to-electronics-in-shenzhen), is listed on Crowd Supply as a Machinery Enchantress project with updated maps and locations and new chapters. We haven't verified who authored which parts, or whether it is in stock; check the page. If you use this wiki, consider buying a copy.
- **Credits in the book:** Andrew “bunnie” Huang (author, editor, design and layout); **Celia Wang** (translations); Miran Lipovača (illustrations); publisher Sutajio Ko-Usagi PTE LTD (Kosagi), Singapore. The book thanks Celia Wang for "numerous pages" of translations "all in her spare time", and notes that errors in translation are the author's.
- **Licence:** © Andrew “bunnie” Huang 2016, some rights reserved, [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). Publisher contact for corrections to the original: ptt-feedback@kosagi.com.

## What we took, and what we didn't
- **Text only.** We did not copy the illustrations or the map images.
- **Phrasebook:** all four "Point-to-Translate" sections (Components, Tools & Tooling, Sealing the Deal, Getting Around) transcribed into [structured data](https://github.com/hansstam86/shenzhen-wiki/tree/main/_data/phrasebook) with English, 汉字, pinyin and notes, and made searchable. Start at the [phrasebook](../../phrasebook/).
- **Topic pages:** the introduction chapters and the "Getting To Shenzhen, and Back Again" chapter, reshaped as wiki topics and **updated for 2026 where we found sources**. His 2016 text is always labelled "2016".
- **2016 maps:** the notes are used to enrich place pages and the [2016 field guide](../../topics/huaqiangbei-2016-field-guide/).

## Why the wiki is now non-commercial
CC BY-NC-SA means anything built on the guide must carry the same licence. So the wiki's **text content is CC BY-NC-SA 4.0**, not the CC BY-SA we started with. Practically: no ads, and you may not sell this content. Code (layouts, CSS, JS) stays MIT. Every page that uses material from the guide has a credit box at the bottom.

## Pages that use it
{% assign bpages = site.topics | concat: site.places | concat: site.districts | where: "bunnie", true %}
<ul class="cols">
{% for p in bpages %}<li><a href="{{ p.url | relative_url }}">{{ p.title | default: p.name_en }}</a></li>
{% endfor %}
<li><a href="{{ '/phrasebook/' | relative_url }}">Phrasebook (4 sets)</a></li>
</ul>
