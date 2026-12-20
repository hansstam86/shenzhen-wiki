---
layout: page
title: Image credits
---
Every photo on this wiki is reused under a free licence (public domain / CC0, CC BY or CC BY-SA). Each photo shows its credit under the picture; this page lists them all. Images are resized copies of the originals, hosted here (never hot-linked). Each image stays under **its own** licence, separate from the wiki text (CC BY-NC-SA 4.0).

Most come from [Wikimedia Commons](https://commons.wikimedia.org/). Click "source" for the original file page with the full licence text and history.

📷 **Got a photo of Shenzhen?** Your own photo is the best kind. See [how to add one]({{ site.repo }}/blob/main/CONTRIBUTING.md#adding-photos).

**{{ site.data.images | size }} images.**

<ul class="credits-list">
{% for entry in site.data.images %}{% assign f = entry[0] %}{% assign im = entry[1] %}
<li id="{{ f | replace: '.jpg', '' }}"><img src="{{ im.dir | prepend: '/assets/img/' | append: '/' | append: f | replace: '.jpg', '-t.jpg' | relative_url }}" alt="" width="96" loading="lazy" decoding="async">
<b>{{ im.title | replace: '.jpg', '' | replace: '.JPG', '' | replace: '.png', '' | truncate: 90 }}</b><br>
{% include credit.html file=f %} · <a href="{{ im.source_url }}" rel="noopener">source</a>{% if im.date and im.date != '' %} · {{ im.date }}{% endif %}</li>
{% endfor %}
</ul>
