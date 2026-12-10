---
layout: page
title: cv
permalink: /cv/
nav: false # TODO: set to true once assets/pdf/cv.pdf exists
nav_order: 6
description:
---

{% assign cv = site.static_files | where: "path", "/assets/pdf/cv.pdf" | first %}
{% if cv %}

<p><a class="btn btn-sm z-depth-0" href="{{ cv.path | relative_url }}" style="border:1px solid var(--global-text-color)"><i class="fa-solid fa-file-pdf"></i> Download CV (PDF)</a></p>
<object data="{{ cv.path | relative_url }}" type="application/pdf" width="100%" style="height:80vh;border:1px solid var(--global-divider-color)">
  <p><a href="{{ cv.path | relative_url }}">Open the CV</a></p>
</object>
{% endif %}

{% if site.data.talks.size > 0 %}

## talks

<ul>
{% for t in site.data.talks %}
  <li>
    <strong>{{ t.title }}</strong>. {{ t.event }}{% if t.place %}, {{ t.place }}{% endif %}, {{ t.date | date: "%b %Y" }}.
    {% if t.slides %}<a href="{{ t.slides | relative_url }}">slides</a>{% endif %}
    {% if t.video %}{% if t.slides %} &middot; {% endif %}<a href="{{ t.video }}">video</a>{% endif %}
  </li>
{% endfor %}
</ul>
{% endif %}
