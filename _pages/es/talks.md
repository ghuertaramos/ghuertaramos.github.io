---
layout: archive
title: Charlas y presentaciones
permalink: /es/talks/
lang: es
translation_of: /talks/
author_profile: true
---

{% if site.talkmap_link == true %}

<p style="text-decoration:underline;"><a href="/es/talkmap.html">Ver un mapa de los lugares donde he dado charlas</a></p>

{% endif %}

{% for post in site.talks reversed %}
  {% include archive-single-talk.html %}
{% endfor %}
