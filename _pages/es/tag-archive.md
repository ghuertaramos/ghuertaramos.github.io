---
layout: archive
title: Etiquetas
permalink: /es/tags/
lang: es
translation_of: /tags/
author_profile: true
---

{% include base_path %}

{%- assign tags = site.tags | sort -%}

<p class="tag-cloud">
  {% for t in tags %}
    {% capture tag_name %}{{ t[0] }}{% endcapture %}
    <a href="#{{ tag_name | slugify }}">#{{ tag_name }} <span class="tag-count">{{ t[1] | size }}</span></a>{% unless forloop.last %} · {% endunless %}
  {% endfor %}
</p>
<hr/>

{% for t in tags %}
  {% capture tag_name %}{{ t[0] }}{% endcapture %}
  {% assign posts = t[1] | sort:"date" | reverse %}
  <h2 id="{{ tag_name | slugify }}" class="archive__subtitle">#{{ tag_name }} <span class="tag-count">{{ posts | size }}</span></h2>
  {% for post in posts %}
    {% include archive-single.html %}
  {% endfor %}
{% endfor %}
