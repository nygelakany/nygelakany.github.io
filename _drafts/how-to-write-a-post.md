---
layout: post
title: How to write a post
date: 2026-12-10
description: One-line summary shown in the blog list.
tags: [research]
categories: [notes]
---

This file is a template and is never published (files in `_drafts/` are skipped).

To publish a post, copy this file to `_posts/YYYY-MM-DD-short-title.md`, edit the front matter
above, and write in Markdown below. Math works with `$$ ... $$`, code with fenced blocks,
and images with `{% raw %}{% include figure.liquid path="assets/img/your-image.jpg" %}{% endraw %}`.

To announce something short (a talk, an award, a new video), add a file to `_news/` instead:

```markdown
---
layout: post
date: 2026-12-10
inline: true
---

One sentence with a [link](https://example.com).
```
