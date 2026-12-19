# FreewarStyles

Dunkler, schlichter Style für das Browsergame [Freewar.de](https://www.freewar.de) mit eingebauten Modulen.

## Nutzung

In Freewar unter *Einstellungen / Style ändern* diese Adresse eintragen:

```
https://moranon.github.io/FreewarStyles/style.css
```

## Bauen

`style.css` wird aus `quellen/` erzeugt. Eigene Änderungen gehören in `quellen/grundstyle.css`,
`quellen/layout.css` oder `quellen/anpassungen.css`, danach:

```bash
python3 build.py
```

## Herkunft der Module

Die Module stammen nicht von mir:

- [Zabuzard/FreewarStyles](https://github.com/Zabuzard/FreewarStyles): alles unter `quellen/module/modules` und `quellen/module/user` sowie die SVG-Symbole
- [pashorizer.github.io](https://pashorizer.github.io): `quellen/module/extern` sowie die PNG- und GIF-Symbole
- Die Live-Bilder im Banner kommen von `freewar.zocker.eu`
