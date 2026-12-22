# Figuren v4: geschlossene Meshes, neue Texturen, natürlichere Bewegung (24.11.2026)

Löst den Stand aus `squad-charaktere-ue-ready` und `squad-charaktere-animation` ab. Alle zwölf Figuren sind neu aufgebaut, im Spiel und auf dem iPad installiert (Build 24.11.2026, 16:19, gestartet). Die Meshy-Originale lagen auf dem Mac nicht vor, darum ist alles aus den bisherigen 20'000-Dreieck-Figuren und ihren Texturen entstanden.

## Was vorher störte

- Die Meshes bestanden aus rund 2000 losen Splittern. Aus der Nähe sah man Risse, Löcher und harte Kanten.
- Die Texturen hatten je Dreieck eine eigene kleine Insel. Jedes Dreieck hatte einen eigenen Helligkeitsversatz, Gesichter wirkten wie Mosaik.
- Bewegungen schalteten hart um. Die Waffe war immer im Anschlag, der Oberkörper folgte dem Blick nicht.
- Hände waren flach und gespreizt, die linke Hand lag neben dem Gewehr.

## Modelle und Texturen

Ablauf je Figur:

1. **Altes Mesh ausgeben** (Blender, Hintergrund): `Charaktere/Skripte/v4_export_obj.py` schreibt `Charaktere/v4/alt/<ID>.obj` in Zentimetern.
2. **Neu aufbauen** (Rechenumgebung, Python mit open3d und xatlas): `Charaktere/Skripte/v4_pipe.py` mit `lib.py`. Rund 1,5 Minuten je Figur.
   - Punktwolke aus dem alten Mesh, daraus eine geschlossene Fläche (Poisson, Tiefe 9).
   - Auf 400'000 Dreiecke reduziert und mit 45 Durchgängen geglättet (Taubin). Das nimmt die Abdrücke der alten Dreiecke heraus.
   - Spiel-Mesh mit 30'000 Dreiecken, ein zusammenhängendes Teil.
   - Neuer UV-Atlas mit xatlas, 2048², rund 48 % belegt.
   - Basisfarbe und ORM vom alten Mesh übertragen (nächster Punkt).
   - **Facetten-Ausgleich:** je altem Dreieck ein Helligkeitsfaktor, der kleine Sprünge an den Dreiecksgrenzen schliesst. Grosse Sprünge gelten als Motiv und bleiben. Das hat die Gesichter am stärksten verbessert.
   - Normalmap 2048² aus dem geglätteten Hoch-Mesh plus Feinrelief aus der Helligkeit (Stärke 1,5). Grün-Kanal für Unreal gedreht.
   - Umgebungsverdeckung gerechnet: in ORM-Rot und leicht in die Farbe.
   - Ausgabe nach `Charaktere/v4/neu/<ID>/` (OBJ, `T_<ID>_BC/N/ORM.png`).
3. **Binden** (Blender, Hintergrund): `Charaktere/Skripte/v4_rig.py`.
   - Skelett aus `UE_Export_v3` (Mannequin-Achsen, 33 Bones).
   - Automatische Gewichte (Bone Heat) über ein Hilfsskelett mit Bones entlang der Glieder. Das echte Skelett zeigt mit seinen Bones quer und taugt dafür nicht.
   - Vorher die an den UV-Nähten verdoppelten Punkte verschmelzen, sonst scheitert Bone Heat.
   - Finger leicht gekrümmt (38° am Grundgelenk, 48° am Mittelgelenk), weil es keine Finger-Bones gibt.
   - Ausgabe `Charaktere/UE_Export_v4/<ID>/SK_<ID>.fbx`, Glättungsgruppen an (`mesh_smooth_type='FACE'`).
4. **Nach Unreal:** `Gelaende/scripts/160_figuren_v4.py` als Commandlet über `Gelaende/scripts/ue_py.sh`. Der Editor muss dabei geschlossen sein.
   - Texturen, Mesh auf `SK_Mannequin`, Material-Instanz `MI_<ID>`, vier LOD-Stufen (rund 25'000 / 8'500 / 5'000 / 2'800 Punkte). Automatische LODs gehen jetzt, weil die Meshes zusammenhängen.
   - Alte Meshes liegen als `/Game/Sakura/_Alt_Figuren/SKM_<ID>_v3`.

Material `M_SakuraFigur` neu: Basisfarbe mit Stoff-Randlicht (Fresnel), Normal plus gekacheltes Feinkorn (`T_FigurKorn_N`), ORM als Masken-Textur. Regler: `KornKachelung` 75, `KornStaerke` 0,2, `Randlicht` 0,55, `Helligkeit` 1,12, `Metall` 0,6, `Glanz` 0,32.

Waffe: neues dunkles Material `M_SakuraWaffe` (`161_waffe_material.py`) statt des hellgrauen Vorlagen-Gewehrs.

## Bewegung

Neue Dateien `SakuraAnim.h/.cpp`: `USakuraAnimInstance` mit eigenem Proxy, ohne Animation Blueprint. `ASakuraCharacter::UpdateAnimation` füllt pro Bild den Zustand.

- **Überblenden:** jeder Clip hat ein Gewicht, das in 0,22 s zum Sollwert läuft. Bis zu sechs Clips gleichzeitig.
- **Gehen und Laufen in 8 Richtungen:** `MF_Rifle_Walk_*` und `MF_Rifle_Jog_*`, nach Tempo gemischt (Gehen 215, Laufen 470 cm/s). Die Schrittphase folgt dem Tempo, die Füsse rutschen weniger.
- **Waffe gesenkt:** ohne Ziel, Anschlag oder Schuss in den letzten 2,5 s hält die Figur das Gewehr 25° tiefer und schaut geradeaus. Beim Zielen, Schiessen oder wenn die KI ein Ziel hat, geht die Waffe hoch.
- **Blick hoch und runter:** der Oberkörper (spine_02 bis spine_05) folgt dem Zielwinkel, bis ±65°.
- **Linke Hand am Gewehr:** Zwei-Bone-IK auf die Lage von `ik_hand_l` relativ zur Waffenhand. Nur stehend, weil die Mixamo-Clips für Knien und Liegen keine IK-Bones führen.
- **Rückstoss, Atmen, Neigen:** kurzer Ruck beim Schuss, leichtes Atmen, Neigen beim Seitwärtslaufen und in Kurven.
- **Treffer:** sinken die Lebenspunkte, zuckt die Figur kurz (`MM_HitReact_*`).
- **Fallen:** einer von sechs Clips (`MM_Death_*`), eingeblendet statt hart umgeschaltet.
- Jede Figur hat einen eigenen Takt, das Squad atmet nicht synchron.

`OperationSakura.Build.cs` braucht dafür das Modul `AnimationCore`.

## Figurenschau zum Prüfen

`SakuraFotoParade.cpp`: `?Foto=<Name>?FotoParade=<Modus>` stellt alle zwölf in eine Reihe und macht Bilder nach `Saved/Fotos`.

- Modi: `stehen`, `gehen`, `lauf`, `seit`, `ziel`, `hoch`, `tief`, `knien`, `liegen`, `tot`.
- `FotoNur=<Figur>` nur eine Figur, `FotoSatz=reihe` nur Übersichten, `FotoSatz=einzeln` nur Einzelbilder (vorn, nah, hinten, schräg).
- Beim ersten Start nach einem Material-Import ist die Figur grau, weil die Shader noch kompilieren. Einmal vorlaufen lassen.

## Geprüft

- Figurenschau in allen Modi angesehen: stehen, laufen, zielen, Blick hoch, knien, liegen, fallen.
- Ein Gefecht in `gh_test_kontakt` lief 25 s ohne Absturz, mit 25 Treffern.
- iPad-Build baut, installiert und startet. Auf dem iPad selbst nicht angesehen.

## Stolpersteine

- Unreal importiert FBX jetzt über Interchange. Ohne Glättungsgruppen werden die Normalen hart.
- Textur-Parameter im Material brauchen eine Vorgabe-Textur, die zur Sampler-Art passt. Sonst kompiliert das Material nicht und das Spiel zeigt das graue Standardmaterial.
- ORM mit Kompression «Masks» verlangt die Sampler-Art «Masks».
- Figuren ohne Controller fallen nicht von selbst auf den Boden. Die Parade sucht den Boden selbst.

## Sicherungen

- Quellcode vorher: `_sicherung/Source_2026-11-24_vor_Figuren2`.
- Figuren und Materialien vorher: `_sicherung/Characters_2026-11-24_v3`.

## Grenzen und offen

- Die Schärfe der Texturen ist durch die alten Texturen begrenzt (rund 1 cm je Bildpunkt). Aus einem Meter Abstand sind Gesichter weich. Mit den Meshy-Originalen vom Windows-PC (`Pictures/Operation Sakura/Originale`) oder einem Meshy-Schlüssel in Blender liesse sich dieselbe Kette mit scharfen Quellen fahren.
- Keine Finger-Bones: die Hände sind fest gekrümmt.
- Mäntel, Fransen und Haare sind starr mit dem Körper verbunden, es gibt keine Stoff-Simulation.
- Knien und Liegen nutzen weiter die Mixamo-Clips, ohne Hand-IK.
- Auf dem iPad nicht gemessen: Bildrate mit den neuen Figuren.
