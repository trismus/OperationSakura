# Wiki 06 – Himmel und Wolken

Ziel: dramatische Quellwolken, dynamisch (ziehend), in zwei Qualitätsstufen (iPad günstig / PC aufwändig).

## Stand
- **iPad-Stufe – Himmelskuppel (fertig, Standard):** grosse Kugel `WolkenKuppel` (Ordner Himmel) mit Material `M_WolkenKuppel`. Sieht sehr gut aus, läuft günstig, Wolken ziehen.
- **PC-Stufe – Volumetric Clouds (vorhanden, aber dünn):** Actor `VolumetricWolken` mit Engine-Standardmaterial `m_SimpleVolumetricCloud_Inst`. Aktuell **ausgeblendet** (hidden in game + im Editor). Das Standardmaterial hat keine Deckungs-/Dichte-Regler, darum sind die Wolken spärlich. Für dramatische Volumetric Clouds braucht es ein **eigenes Volume-Material** (grösserer Aufwand) – offen.

## Wolkentextur
`export/assets/T_Wolken.png` (1024², RGBA): prozedurale, kachelbare Quellwolken. Erzeugt mit FFT-Rauschen (1/f^β), Blumenkohl-Lappen (Billow = 1−|2n−1|), Haufen-Maske; Deckung ~32 %. Generator-Code in der Chat-Historie (noch nicht als Skript). Alpha = Wolkendichte, RGB = Helligkeit (Türme hell, Basis dunkler).

## Material `M_WolkenKuppel` (Projektion über Blickrichtung)
Unlit, Translucent, two-sided. Logik: Richtung vom Kamera-Punkt = normalize(WorldPos − CameraPosWS); UV = (dir.xy / max(dir.z, 0.08)) · 0.45, dann Panner (speed 0.004 / 0.0015) → ziehende Wolken, die zum Horizont zusammenlaufen wie eine echte Wolkendecke. TextureSample T_Wolken: Alpha·Horizont-Fade (SmoothStep 0.06–0.30 auf dir.z) = Opacity; RGB·(1.0,0.93,0.83) warm = Emissive. So scheint der blaue Atmosphärenhimmel durch die Lücken.
- Kuppel-Actor: Engine-Sphere, Skala 5000 (≈2.5 km Radius) um die Kartenmitte (−131000,−50900,0), keine Kollision, kein Schatten. Durch die Blickrichtungs-Projektion ist die Kugelgrösse unkritisch.

## Skripte
- `122_himmel_kuppel.py`: Textur importieren, `M_WolkenKuppel` bauen, `WolkenKuppel` spawnen.
- `123_volumetric.py`: `VolumetricWolken` spawnen/tunen (Kuppel für Test ausblenden).
- `124_volparams.py`: Material-Parameter der Volumetric-Clouds auflisten.
- `125_himmel_default.py`: Kuppel als Standard einblenden, Volumetric ausblenden.

## Umschalter (zwei Stufen) – noch zu bauen
Idee: dome immer an (billig, universell), Volumetric nur auf hoher Stufe dazu/stattdessen. Sauberer Auto-Umschalter nach Gerät/Scalability braucht etwas Blueprint-Logik (BeginPlay liest Qualität, blendet `VolumetricWolken` ein und `WolkenKuppel` aus). Aktuell manuell über die beiden Actors umschaltbar.

## Gelernt
- `MaterialEditingLibrary.connect_material_expressions` (Plural) verbindet Knoten; `connect_material_property` an die Material-Ausgänge.
- `VolumetricCloud` per `spawn_actor_from_class` kann `None` zurückgeben → Actor über Vorher/Nachher-Diff fassen (wie bei LocalFogVolume).
- Datei-Schreiben (device_bash) und UE-Konsolenlauf nicht im selben Schritt parallel starten – UE liest sonst die alte Skriptversion.
