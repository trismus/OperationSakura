# Gelände Oberwil-Lieli: swisstopo → Blender (v0.7)

## Ausschnitt
- LV95: E 2671800–2673200, N 1242300–1243700 (1400 × 1400 m = 1,96 km²), Mitte E 2672500 / N 1243000.
- Enthält: Schiessanlage (300 m, Schusslinie vom Schützenhaus bei Augenweid nach SO Richtung Plattenholz), Südrand Siedlung, Falterhau, Birchhau/Plattenholz (Wald), Rütenen, Bachtobel im Südwesten.
- Höhe 494,1 m bis 615,2 m ü. M.
- Schiessstand (ca. E 2672405 / N 1242907) und Scheibenstand (ca. E 2672670 / N 1242762) aus dem Kartensymbol 1:25000 geschätzt. Im Blender-Render liegt am Ende der Bahn ein Erdwall (Kugelfang) genau dort, der Scheibenstand passt damit sehr wahrscheinlich.

## Datenquellen (alle swisstopo)
- swissALTI3D 0,5 m (Gelände), swissSURFACE3D Raster 0,5 m (Gebäude/Bäume), swissIMAGE per WMS (0,25 m).
- swissTLM3D Strassen und Wege (179 Objekte, Art + Belag) und Gewässer (19) über die Identify-API von api3.geo.admin.ch (layer ch.swisstopo.swisstlm3d-strassen / -gewaessernetz). Die Waldschicht ist über diese API nicht abfragbar, Wald kommt aus dem Höhenmodell.
- Nutzungsbedingungen vor Veröffentlichung prüfen, Quelle angeben.

## Stand v0.7 (Blender 5.3, `Gelaende/oberwil-lieli/oberwil_lieli_gelaende.blend`, 28 MB, eigenständig mit eingepackten Texturen)
- Bäume: 7931 Fichten und 3534 Laubbäume als Instanzen (Geometry Nodes, Instance on Points). Je 3 Varianten: Fichte mit 11 bis 15 hängenden Astetagen (ca. 650 Flächen), Laubbaum mit Stamm, Gabelästen und Kronenballen (ca. 1200 Flächen). Skalierung aus der echten Höhe, Zufallsdrehung und -breite, Kronenfarbe aus dem Luftbild (Attribut `tcol`) mit Rauschen. Positionen in `baumpositionen.npy` (x, y, z, Höhe, Nadelbaum, R, G, B), Skripte `tools/gelaende/baumpositionen.py` und `baeume_blender.py`.
- Datei aufgeräumt: alte Kegelbäume (525'000 Flächen) entfernt, Sammlungen 01_Gelaende bis 05_Kameras, Bodenkarten eingepackt.
- Gebäudeinventar (`Gelaende/oberwil-lieli/gebaeude/`): 159 Einzelgebäude aus der Gebäudemaske (CSV, JSON, GeoJSON in LV95, Karte mit IDs H001 bis H159, sortiert von Nord nach Süd). Pro Gebäude: Position, Grundfläche, Länge/Breite, Firstrichtung, Traufe/First, Dachform, Dachfarbe, Kategorie, Kompaktheit, Abstand zu Schiessstand und Scheibenstand. Summe Grundfläche 34'900 m². Kategorien: 93 Wohnhaus/Nebengebäude, 15 Wohnhaus mit Anbau, 18 Kleinbau/Garage, 25 Gewächshaus/Tunnel, 8 Grossbau/Komplex. Dachformen sind aus dem Höhenmodell geschätzt (Satteldach 26, Walmdach 25, Zeltdach 29, Flachdach 54, Tunnel 25) und teils unsicher. 29 Gebäude sind mit `teilen?` markiert (Anbauten, zusammenhängende Komplexe).
- Häuser verfeinert (`haeuser_blender.py`): 130 Gebäude als Einzelobjekte `Haus_Hxxx` mit Wänden, Satteldach/Walmdach/Flachdach (Dachüberstand), Kamin, rund 2100 Fenstern, Tür, Dachfarbe aus dem Luftbild, Putzfarben in 6 Varianten, Gewächshäuser als Folientunnel. Die 29 Komplexfälle bleiben als alte Höhenraster-Klötze stehen.
- Schiessanlage (`schiessanlage_blender.py`): Das Schützenhaus ist H100 (Walmdach, 17,9 × 15,6 m, Front nach SO zur Scheibenanlage). Davor Betonplatte 19,6 × 3,5 m, Blechvordach auf 5 Stützen, 11 Schiessstände im Abstand 1,5 m (Schiessöffnung, Fensterbank, Matte, Auflagebock, Trennwände, Nummern 1 bis 11), Fahnenmast mit Schweizer Fahne. Scheibenanlage aus dem Luftbild gemessen bei E 2672672.7 / N 1242755 (305 m vom Haus, quer zur Schussrichtung): Betonwand 17,6 m, 11 Scheiben (1 m, Spiegel) auf Holzrahmen, Nummern, 2 rote Warnfahnen, Erdwall (Kugelfang) dahinter aus dem Gelände. Die 11 Stände und der Abstand 1,5 m sind eine Annahme nach der 300-m-Norm. Die alten Marker bleiben im Viewport, sind aber nicht gerendert.
- Unreal-Vorbereitung (`tools/unreal/`, Anleitung `README_unreal.md`): Landscape-Paket (Heightmap als .r16, 5 Gewichtskarten, Scale 138.8889/138.8889/23.6547, Location -70000/-70000/5464.59), `baeume.csv` (11'465 Bäume in cm), `strassen.json` (198 Linien), FBX-Export aus Blender (130 Häuser, Schiessanlage, Gebäudereste, 6 Baumvarianten) mit `haeuser.csv` und `materialien.json`, Aufbau-Skript für Unreal. Koordinaten: x·100, −y·100, z·100. In Unreal noch nicht getestet.
- Strassen/Wege als Bänder aus swissTLM3D (Hartbelag = Asphalt, sonst Kies), Bäche als Flächen.
- Boden: Bodenbedeckungs-Karte aus dem Luftbild (Gras 42 %, Stoppelfeld 18 %, Acker 0,5 %, Wald 37 %; `landcover_gsp_2048.png` = R Gras / G Stoppel / B Acker, `landcover_wald_2048.png`). Pro Klasse eigenes Nahdetail (Grasbüschel, Halmstruktur, Furchen, Laubstreu) mit Bump, plus Entsättigung.
- Himmel Nishita, 3 Kameras (Übersicht, Schiesslinie, Waldrand).
- Masken und Vektoren für die Engine: `maske_gebaeude_wald_strassen_1009.png` (R Gebäude / G Wald / B Strassen), `swisstlm3d_strassen_gewaesser.geojson.json`, Heightmaps 1009/2017 (16 Bit, 0 = 494,09 m, 65535 = 615,20 m).
- Hinweise: Welt-Volumen (Dunst) im Cycles-Render führte zu schwarzem Bild, deaktiviert. Beim Skalieren von RGBA-PNGs verrechnet PIL die Farbe mit Alpha, deshalb Masken ohne Alpha speichern. Das Bodenmaterial wurde direkt in Blender gebaut und ist noch nicht in `tools/gelaende/build2.py`.

## Offen / nächste Schritte
- Waldboden und Wege aus der Nähe prüfen, Acker-Klasse ist fast leer (Schwellen anpassen).
- Gras/Büsche als Geometrie, Zäune, Mauern. Schiessanlage: Anzeigergraben und Zugvorrichtung, Schiessstand-Innenraum, Schusslinie/Distanztafeln, Details mit dem echten Aufbau abgleichen.
- Büsche und Unterholz am Waldrand, Dunst über Kamera-Pass statt Weltvolumen. Im Viewport sind rund 10 Mio. Flächen schwer: Modifier `Baeume` bei Bedarf abschalten oder Solid-Ansicht nutzen.
- Gebäude: 29 Komplexfälle teilen und modellieren, Dachformen per Luftbild prüfen, swissBUILDINGS3D (echte Dachformen) als Alternative, Garagen/Schuppen genauer.
- Unreal: Landscape importieren, `aufbau_unreal.py` testen, Landscape-Material mit 5 Schichten, Strassenmeshes, Himmel/Licht.
- Fiktive Ortsnamen und Abgleich der Stellung mit Operation 1.
