---
layout: archive
title: Mapa del sitio
permalink: /es/sitemap/
lang: es
translation_of: /sitemap/
author_profile: true
---

{% include base_path %}

Lista de las páginas, entradas y colecciones del sitio. También está disponible una [versión XML]({{ "/sitemap.xml" | relative_url }}).

<h2>Páginas</h2>
{% for post in site.pages %}
  {% if post.lang == 'es' %}{% include archive-single.html %}{% endif %}
{% endfor %}

<h2>Entradas</h2>
{% for post in site.posts %}
  {% include archive-single.html %}
{% endfor %}

{% capture written_label %}'None'{% endcapture %}

{% for collection in site.collections %}
{% unless collection.output == false or collection.label == "posts" %}
  {% capture label %}{{ collection.label }}{% endcapture %}
  {% if label != written_label %}
  <h2>{{ ui[label] | default: label }}</h2>
  {% capture written_label %}{{ label }}{% endcapture %}
  {% endif %}
{% endunless %}
{% for post in collection.docs %}
  {% unless collection.output == false or collection.label == "posts" %}
  {% include archive-single.html %}
  {% endunless %}
{% endfor %}
{% endfor %}
