# Operation Sakura – Charakter-Factory: Bildvorbereitung (v1, 17.11.2026)

Erste Stufe der Factory: Die zwölf Figuren der beiden Concept-Tafeln (Gruppe Falke, Die Moorkrähen, siehe `squad-charaktere-bildreferenz`) sind pro Ansicht freigestellt und für einen 3D-Generator aufbereitet. Entscheid (17.11.2026): zuerst nur Bildvorbereitung, Generator folgt später (im Blender-MCP sind Meshy, Tripo, Hunyuan3D, Hyper3D weiter ausgeschaltet, siehe `squad-charaktere-blender`).

## Ergebnis (ZIP `Operation_Sakura_Charakter_Factory`)
- Pro Figur: `views_original/` (Ausschnitte, transparent), `input_1024/` (1024×1024, gleicher Massstab, Füsse auf einer Linie), `<ID>_multiview_4up.png` (Front | Links | Rücken | Rechts, 4096×1024), `<ID>_turnaround_all_views.png`. Dazu `manifest.json` und README.
- IDs: `G1_Brand`, `G2_Hug`, `G3_Moser`, `G4_Keller`, `G5_Frei`, `G6_Lang`, `R1_Rabe`, `R2_Nadel`, `R3_Kessel`, `R4_Geist`, `R5_Bonbon`, `R6_Funke`.
- Ansichten: Rebellen 4 (`front`, `back`, `side_R`, `side_L`), Gruppe Falke 6 (`front`, `side_L`, `back`, `side_R`, `side_R_alt`, `back_alt`). `side_L` = Figur blickt nach links, `side_R` = blickt nach rechts.

## Methode
Python (PIL, SciPy): Panels und Ansichten über Lücken und Naht-Suche getrennt (die Figuren hängen über Bodenschatten zusammen), Freistellung über Umriss und Sättigung, Papierreste zwischen den Beinen entfernt, Skalierung pro Figur von der Frontansicht.

## Grenzen
- Die Tafeln haben nur 1774×887 px, eine Figur ist etwa 340–390 px hoch. Die 1024er-Eingaben sind hochskaliert (ca. 2,7×) und ohne zusätzliches Detail. Für bessere Modelle: Tafeln in höherer Auflösung erzeugen oder KI-Upscaler nutzen.
- Freistellung ist automatisch. Bei den Ghillie-Anzügen (Keller, Geist) bleiben zwischen den Fransen vereinzelt Papierreste.
- Alle Figuren sind auf den Tafeln gleich hoch. Echte Grössenunterschiede kommen erst in Blender.

## Nächste Schritte
- Generator wählen und einschalten (Meshy empfohlen), Rabe als Test, danach die anderen elf.
- Offen: Kopfgrösse-/Proportionsvarianten, Waffen fest oder getrennt (siehe `squad-charaktere-blender`).
