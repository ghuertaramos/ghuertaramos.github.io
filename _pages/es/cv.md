---
layout: archive
cv_page: true
title: CV
permalink: /es/cv/
lang: es
translation_of: /cv/
author_profile: true
---

{% include base_path %}

<h1>Publicaciones</h1>
{% assign pubs = site.publications | sort:"date" | reverse %}

<ul class="bibliography">
{% for post in pubs %}
  <li>
    {{ post.citation | default: post.title }}
  </li>
{% endfor %}
</ul>

  
Formación académica
======
* Doctorado en Biología Evolutiva, UNAM (próximamente)
* Maestría en Sistemática, INECOL A.C.
* Licenciatura en Biología, BUAP

Asesoría de tesis
======
* Licenciatura — **Karen Daneb Pérez Arroyo** (2024). Tesis: “Dependencia de polinizadores y reproducción autónoma a lo largo del gradiente altitudinal del Nevado de Colima”. Coasesoría con la Dra. Silvana Martén-Rodríguez.
  -   [TESIUNAM](https://hdl.handle.net/20.500.14330/TES01000864396){:target="_blank" rel="noopener"}

Docencia
======
**ENES–Morelia, UNAM — Licenciatura en Ecología**

**Profesor de asignatura**
- Ecología de Campo II (2025)
- Ecología Forestal (2025)
- Sistemática (2023, 2025)
- Biodiversidad V: Biología Vegetal (2023)

**Ayudante de docencia**
- Temas Selectos de Ecología Funcional (2024)
- Ecología de Campo II (2023, 2024)
- Sistemática (2019, 2024)
- Biodiversidad V: Biología Vegetal (2018, 2019, 2020, 2024, 2025)
  
Habilidades
======
* **Laboratorio molecular**
  * Extracción de ADN y amplificación por PCR
  * Preparación y análisis de bibliotecas Illumina
  * Preparación y visualización de muestras mediante microscopía de fluorescencia
* **Informática**
  * Línea de comandos
  * Programación en R
  * Markdown
  * Control de versiones (Git)
  * Cómputo de alto rendimiento
* **Biología de campo**
  * Colecta e identificación de plantas
  * Biología experimental de la polinización
 
Sociedades científicas
======
* [SORTEE — Society for Open, Reliable, and Transparent Ecology and Evolution](https://sortee.org/){:target="_blank" rel="noopener"}
* [Red Mexicana de Biología Evolutiva (REMBE)](https://mexevol.com/){:target="_blank" rel="noopener"}
* [North American Pollinator Protection Campaign (NAPPC)](https://www.pollinator.org/){:target="_blank" rel="noopener"} — Grupo de Trabajo sobre Cambio Climático
* [The Convolvulaceae Network](https://sites.google.com/view/theconvolvulaceaenetwork){:target="_blank" rel="noopener"}
* [Convolvulaceae Taxonomic Expert Network (TEN)](https://about.worldfloraonline.org/tens/convolvulaceae){:target="_blank" rel="noopener"}
* Embajador de iNaturalist
* Mentor de GBIF
