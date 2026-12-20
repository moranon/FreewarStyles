# FreewarStyles

Dunkler, schlichter Style für das Browsergame [Freewar.de](https://www.freewar.de) mit eingebauten Modulen.

## Nutzung

In Freewar unter *Einstellungen / Style ändern* diese Adresse eintragen:

```
https://moranon.github.io/FreewarStyles/style.css
```

Was die Farben und Symbole bedeuten, steht in [FARBEN.md](FARBEN.md).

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
- [Style-Generator von freewar.zocker.eu](https://freewar.zocker.eu/style/style_gen/) (Mordino Mordas): Preise für Welt 7 und Item-Hinweise in `quellen/preise_w7.json`
- Die Live-Bilder im Banner kommen von `freewar.zocker.eu`

Eigene Daten: `quellen/shop_max.json` (höchster Shop-Ankauf, +15 %) und `quellen/markt_w1.json` (Markthalle Welt 1, mit Stand).
