---
layout: default
title: Wanted pages
---
<h1>Wanted pages <span class="zh">待写的页面</span></h1>
<p>Pages nobody has written yet. Pick one, click the link, and GitHub opens a new file for you. Copy in the <a href="{{ site.repo }}/blob/main/templates/place.md">template</a>, fill in what you know, and submit. A short true page beats a long guessed one. Only businesses and public places, no private individuals.</p>
<ol class="wanted">
{% for w in site.data.wanted %}
<li><b>{{ w.title }}</b> <small>{{ w.hint }}</small> <a href="{{ site.repo }}/new/main/_topics?filename={{ w.slug }}.md">✏️ write it</a></li>
{% endfor %}
</ol>
