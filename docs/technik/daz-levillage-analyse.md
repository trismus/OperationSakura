# DAZ Le Village: Analyse für Sakura (30.11.2026)

Ordner `~/Downloads/LeVillage`, 40 MB, Künstler Faveral, Poser-Produkte von ca. 2005 (OBJ + Poser `.pp2`/`.cr2`, DAZ-Studio-Materialskripte `.ds`). Französische Dorfhäuser aus Stein.

| Produkt (SKU) | Geometrie im Ordner | Dreiecke | Grösse (m, B × H × T) | Materialgruppen |
|---|---|---|---|---|
| Church (7648) | ja | 32'059 | 33,9 × 36,7 × 26,5 | 15 |
| Book Store (7651) | ja | 41'155 | 9,3 × 17,5 × 7,6 | 42 |
| Wine Store (7664) | ja, + Fass, Glas, 3 Flaschen | 33'928 (Fass 932, Glas 1'120, Flasche 448) | 10,1 × 16,9 × 9,7 | 24 |
| Pharmacy (7665) | ja | 49'170 | 11,4 × 18,3 × 12,0 | 44 |
| Bistrot (7642) | **nein**, nur Materialskripte (`-02 StudioCF`) | – | – | – |
| Road Pack (7685) | **nein**, nur Materialskripte (Ampel, Schilder, Strassenlampen, Bänke, Strommast, Strassen, Platz) | – | – | – |

Für Bistrot und Road Pack fehlen die Pakete `IM00007642-01` und `IM00007685-01` mit den OBJ-Dateien. Neu herunterladen, falls gewünscht.

Einheiten: Poser-Einheiten, 1 PU = 2,62128 m (in Tabelle umgerechnet).

## Texturen
- Nur Farbe (Diffuse) plus einige Transparenzmasken (`*Trans.jpg`), 512² bis 3000², Licht und Schatten teilweise eingebacken. Keine Normal-, Bump- oder Roughness-Maps.
- Kirche `LV-Church-P3` (3000²): Bruchsteinmauer mit Eckquadern, ordentliche Qualität. Für PBR müssten Normal/Roughness aus der Farbe abgeleitet werden.

## Eignung für Sakura
- Stil: französische Stadthäuser (3–4 Geschosse, Fensterläden, Ladengeschäfte, Mansarddach). Passt **nicht** zu den Aargauer/Reusstal-Dörfern (Bauernhäuser, Vielzweckbauten).
- **Kirche**: am ehesten brauchbar. Romanische Steinkirche mit Spitzturm, als Dorfkirche denkbar. 32'000 Dreiecke ist für ein Einzelgebäude im Dorf vertretbar, mit LOD.
- Läden (Buch, Wein, Apotheke): nur für eine kleinstädtische Szene, nicht für das aktuelle Setting.
- Weinfass, Glas, Flaschen: kleine, leichte Requisiten, sofort nutzbar.
- Road Pack wäre interessant (Ampel, Schilder, Strassenlampen, Strommast), ist aber unvollständig und französisch (Schilder anpassen).

## Lizenz
- Church: Interactive License $10 (daz3d.com/le-village-church). Die anderen Produkte nicht geprüft, vermutlich ähnlich günstig.

## Empfehlung
Nur die Kirche (+ evtl. Fass/Flaschen) übernehmen, wenn eine Steinkirche gebraucht wird. Ablauf: OBJ in Blender, Massstab ×2,62128, Materialgruppen zusammenfassen, Normal Map ableiten, LOD, FBX.
