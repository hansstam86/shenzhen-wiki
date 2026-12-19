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

<h2>Wanted per district</h2>
<p>Each <a href="{{ '/districts/' | relative_url }}">district page</a> ends with its own wanted list. Same deal: click, GitHub opens a new file, fill in what you know.</p>
{% assign wds = site.districts | sort: "order" %}
{% for d in wds %}{% if d.wanted and d.wanted.size > 0 %}
<h3><a href="{{ d.url | relative_url }}">{{ d.title }}</a> <span class="zh">{{ d.title_zh }}</span></h3>
<ul>
{% for w in d.wanted %}<li><b>{{ w.title }}</b> <small>{{ w.hint }}</small> <a href="{{ site.repo }}/new/main/_places?filename={{ w.slug }}.md">✏️ write it</a></li>
{% endfor %}
</ul>
{% endif %}{% endfor %}
