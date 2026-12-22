# Squad-Charaktere: 3D-Originale von Meshy (Stand 18.11.2026)

## Ergebnis
Alle 12 Figuren wurden mit Meshy (Image-to-3D, Modus A-Pose, Eingabe = Frontansicht 1024², neutraler grauer Grund) generiert und liegen unverändert und unreduziert auf dem Mac in `~/Pictures/Operation Sakura/Originale/<ID>_meshy_original.blend` (Mesh + Original-Texturen 2048², je 49–214 MB).

IDs: R1_Rabe, R2_Nadel, R3_Kessel, R4_Geist, R5_Bonbon, R6_Funke, G1_Brand, G2_Hug, G3_Moser, G4_Keller, G5_Frei, G6_Lang.
Eingabebilder: `~/Pictures/Operation Sakura/Eingabe/`. Skript: `Skripte/lod_pipeline.py`.
Übersichtsszene mit allen 12 in zwei Reihen (vorne Moorkrähen, hinten Falken, Material-Vorschau, mit den Originalen verknüpft): `Operation_Sakura_Figuren_12.blend`.

## Rohdaten pro Figur (Punkte, Höhe laut Meshy)
Rabe 1,30 Mio. (1,8 m) · Nadel 0,76 Mio. (1,7) · Kessel 1,52 Mio. (1,8) · Geist 2,35 Mio. (1,7) · Bonbon 1,00 Mio. (1,7) · Funke 0,83 Mio. (1,8) · Brand 0,80 Mio. (1,75, neue Version ohne Gewehr) · Hug 0,46 Mio. (1,75) · Moser 0,94 Mio. (1,8) · Keller 1,64 Mio. (1,8) · Frei 0,67 Mio. (1,8) · Lang 0,67 Mio. (1,8).
Meshy rundet die Körpergrösse; die geplanten Grössen aus den Factsheets (z. B. Rabe 1,84, Kessel 1,90) müssen beim Rig/Import per Skalierung angepasst werden.

## Brand ohne Gewehr
Die erste Brand-Vorlage zeigte ein Gewehr vor der Brust, das ins Modell eingebacken war. Neue Vorlage: Gewehr, Magazin und Griffhand per mustertreuem Inpainting entfernt (`Eingabe/G1_Brand_ohne_Gewehr_front_1024_grau.png`), danach neu mit Meshy generiert. Die alte Version liegt als `Originale/G1_Brand_alt_mit_Gewehr_meshy_original.blend`. Schwäche der Vorlage: Die ergänzte Fläche links an der Brust ist ein unruhiges Tarnmuster, die Weste ist dort teilweise durch Tarnstoff ersetzt. Bei Bedarf ein sauberes Bild mit einem Bildgenerator erzeugen und Brand nochmals generieren.

## A-Pose
Alle Modelle sind symmetrische A-Posen. Grob gemessener Armwinkel zur Senkrechten (ohne die neue Brand-Version): 19–38°. Eng (19–25°): Frei, Nadel, Funke, Hug, Moser, Bonbon. Breiter (33–38°): Keller, Lang, Geist, Kessel. Angleichen im Rig-Schritt.

## Entscheidungen
- Keine eigene Reduktion mehr: Meshy-Remesh mit Zieldreieckszahl soll genutzt werden. Das Blender-Tool (generate_3d) hat keinen Parameter für die Polygonzahl, das Remesh läuft deshalb über die Meshy-Webseite (Christian remeshed, lädt GLB in einen Ordner, Import und FBX-Export danach).
- Versuch mit eigener Reduktion (Decimate + UV + Bake auf 10k bzw. 20k, 2K-Texturen mit Farbe/Normal/ORM) funktionierte für Rabe, Kessel, Nadel, Bonbon, Funke, Brand (alte Version), Hug; die FBX-Dateien liegen in den Figurenordnern, sind aber nicht der gewählte Weg.
- Waffen und Rucksack sind separate Module, nicht im Charaktermodell.

## Stolpersteine
- Blender stürzte beim gleichzeitigen Halten mehrerer 1–4-Mio.-Modelle ab (Geist hat allein 2,35 Mio. Punkte). Immer nur ein Originalmodell in der Szene halten und gebackene Bilder sofort auf Platte speichern, sonst gehen sie verloren.
- Nach Neustart ist Meshy im Blender-MCP-Panel (Taste N) wieder aus (Szenen-Eigenschaft `blendermcp_use_meshy`); der API-Schlüssel muss dort nach einem Zurücksetzen von Blender neu eingetragen werden.
- Nie `read_factory_settings` im Blender-MCP ausführen: es schaltet den MCP-Add-on ab und löscht den Meshy-Schlüssel.
- Aufrufe über das Blender-MCP haben ca. 80 s Zeitlimit; längere Läufe laufen im Hintergrund weiter und werden über Dateien/Protokoll geprüft.
- Beim Schreiben einer Originaldatei mit `bpy.data.libraries.write` muss der Objektname frei sein (sonst entsteht `.001`); Leere mit gleichem Namen vorher umbenennen.
- Das Kessel-Objekt hiess in der Szene zeitweise R2_Kessel/R3_Kessel_v1; richtig ist R3_Kessel.

## Offen
- Remesh in Meshy für alle 12, danach Import, A-Pose-Angleichung, UE5-Mannequin-Skelett, Import in Unreal.
