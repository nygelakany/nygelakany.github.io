---
layout: page
title: videos
permalink: /videos/
nav: true
nav_order: 3
description: Lectures and tutorials from my YouTube channel, unLearn with NYgel. Updated automatically every day.
---

{% assign yt = site.data.youtube %}

<style>
  .yt-sub { display: inline-flex; align-items: center; gap: .5em; padding: .45em 1em; border: 1px solid var(--global-text-color); border-radius: 999px; color: var(--global-text-color); font-weight: 500; }
  .yt-sub:hover { background: var(--global-text-color); color: var(--global-bg-color); text-decoration: none; }
  .yt-embed { position: relative; aspect-ratio: 16 / 9; border-radius: 6px; overflow: hidden; background: #000; margin: 1rem 0 .5rem; }
  .yt-embed iframe { position: absolute; inset: 0; width: 100%; height: 100%; border: 0; }
  .yt-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(200px, 1fr)); gap: 1.25rem; margin: 1rem 0 2rem; }
  .yt-card { display: block; color: var(--global-text-color); }
  .yt-card:hover { text-decoration: none; color: var(--global-theme-color); }
  .yt-card img { display: block; width: 100%; aspect-ratio: 16 / 9; object-fit: cover; border-radius: 6px; }
  .yt-card .t { margin: .5em 0 0; font-size: .95rem; line-height: 1.35; }
  .yt-card .m { margin: .2em 0 0; font-size: .8rem; color: var(--global-text-color-light); }
</style>

<p><a class="yt-sub" href="{{ yt.channel.url }}?sub_confirmation=1"><i class="fa-brands fa-youtube"></i> Subscribe to {{ yt.channel.title }}</a></p>

{% if yt.latest.size > 0 %}

## latest

{% assign first = yt.latest | first %}

<div class="yt-embed">
  <iframe src="https://www.youtube-nocookie.com/embed/{{ first.id }}" title="{{ first.title | escape }}" loading="lazy" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture; fullscreen" referrerpolicy="strict-origin-when-cross-origin"></iframe>
</div>
<p class="m" style="font-size:.9rem">{{ first.title }} &middot; {{ first.published | date: "%b %-d, %Y" }}</p>

<div class="yt-grid">
  {% for v in yt.latest offset: 1 %}
    <a class="yt-card" href="https://www.youtube.com/watch?v={{ v.id }}">
      <img src="https://i.ytimg.com/vi/{{ v.id }}/mqdefault.jpg" alt="" loading="lazy" width="320" height="180">
      <p class="t">{{ v.title }}</p>
      <p class="m">{{ v.published | date: "%b %-d, %Y" }}</p>
    </a>
  {% endfor %}
</div>
{% endif %}

{% if yt.playlists.size > 0 %}

## courses

<div class="yt-grid">
  {% for p in yt.playlists %}
    <a class="yt-card" href="https://www.youtube.com/playlist?list={{ p.id }}">
      <img src="https://i.ytimg.com/vi/{{ p.first_video }}/mqdefault.jpg" alt="" loading="lazy" width="320" height="180">
      <p class="t">{{ p.title }}</p>
      <p class="m">{{ p.count }}{% if p.count >= 15 %}+{% endif %} videos &middot; updated {{ p.updated | date: "%b %Y" }}</p>
    </a>
  {% endfor %}
</div>
{% endif %}
