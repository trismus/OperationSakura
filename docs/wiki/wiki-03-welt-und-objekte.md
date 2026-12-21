# Wiki 03 – Welt und Objekte

## Koordinaten
- Raster LV95 (EPSG:2056), Kacheln 500 m, 13×7; SW-Ursprung E2667500 / N1240500
- Weltursprung (Blender/UE): E2670750 / N1242250, z_ref 500 m
- UE: x = (E − Eo)·100 cm, y = −(N − No)·100 cm, z = (h − 500)·100 cm
- Heightmap r16: 0 = 300 m, 65535 = 700 m; Landscape-Skalierung XY 99.20635, Z 78.125
- Test-Block Geisshof: NW-Ecke E2669000 / N1243000, 1009×1009 Samples, 16×16 Komponenten à 63 Quads (256 Komponenten); Kacheln E2669000_N1242000, E2669500_N1242000, E2669000_N1242500, E2669500_N1242500
- Landscape-Actor: Ort −175000 / −75000 / 0
- Gemessene Höhen: Geisshof −11999.8 cm (Soll −12000), Reuss −11963.9 cm (Soll −11964)
- Geisshof-Weiler: Zentrum ca. E2669410 / N1242736 → UE ca. (−131000, −50900)

## Level «Geisshöfe» – Inhalt
| Actor / Ordner | Was |
|---|---|
| `Landscape_0` | Gelände, Material `M_GeisshofVorschau` (Luftbild + Nässe-Maske, Regler `MaskStaerke`) |
| `Himmel`: Himmel, Himmelslicht, Nebel, `Schwaden_0..7`, `WolkenKuppel`, `VolumetricWolken` | SkyAtmosphere, SkyLight, Höhennebel + 8 LocalFogVolume; Wolken: Kuppel (aktiv) + Volumetric (aus). Siehe wiki-06 |
| `DirectionalLight` | Sonne, an Atmosphäre gekoppelt, tiefe Abendsonne |
| `Objekte`: `Welt_Strassen`, `Welt_Haeuser`, `Welt_Baeume_A/B/C`, `Welt_Schilf`, `Welt_Buesche` | Instanz-Actors (BP_InstanzTraeger) |
| `Fahrzeuge`: `Auto_01` | Platzhalter-Auto |
| `Start_Rebellen`, `Start_Regierung` | PlayerStarts |
| Welteinstellung | GameMode-Override `GM_Sakura` |

## Spieler
- `/Game/Sakura/Spiel/GM_Sakura` (GameModeBase), `DefaultPawnClass` = `ArchVisCharacter` (Engine-Plugin, in `Sakura.uproject` aktiviert)
- Eingabe: Achsen `MoveForward/MoveRight/Turn/LookUp` auf W/S/D/A und Maus, in den Projekt-Eingabeeinstellungen
- Spawn: noch nicht fest bei den Rebellen (zufällig einer der beiden PlayerStarts)

## Startpunkte (Daten-basiert)
- Rebellen: UE (−165700, −69800, −11314.5), Yaw 33.8, Waldrand NW (Brügglihau)
- Regierung: UE (−96000, −51600, −11413.0), Yaw 175.5, Nordrand Auenwald Ost
- Abstand 720 m, je 381 m zum Hof

## Häuser
- Quelle: `derived/objekte_geisshof.json` (Schlüssel `haeuser`): Footprints aus vec25-Gebäude (älterer Stand), Höhe = 70. Perzentil der nDSM, begrenzt 0–13 m, Mindestgrösse 2.2 m / 12 m². Für die ganze Karte: `objekte_karte.json` (1164 Häuser).
- **Zwei Modelle nach Grösse** (Skript `101_haeuser_mix.py`): Länge ≥ 20 m → **SM_Scheune**, sonst **SM_Bauernhaus**. Geisshof: 7 Bauernhäuser + 6 Scheunen.
- Platzierung: Yaw = −yaw_deg. Bauernhaus X = Länge/10, Y = Breite/8, Z = Höhe/8.8; Scheune X = Länge/24, Y = Breite/10, Z = Höhe/8.2.
- **SM_Bauernhaus** (~2256 Tris), **SM_Scheune / Vielzweckbau** (~456 Tris). Assets `/Game/Sakura/World/Meshes/`, Materialien `Haus_*`.
- Geplant: Textur statt Einzelfarben; evtl. Schopf als drittes, kleines Modell.

## Vegetation
Modelle in Blender (Low-Poly, flache Farben), FBX in `export/assets`, in UE unter `/Game/Sakura/World/Meshes`. Materialien `Veg_*`.
- **Bäume** – **fünf Modelle**, Skript `126_vegetation5.py`, Daten `objekte_geisshof.json/baeume`:
  - 3 Laub: **SM_Laub1** (rund, breit, ~172 Tris), **SM_Laub2** (hoch, schlank, oval), **SM_Laub3** (breit ausladend, Eiche, kurzer Stamm); 2 Tannen: **SM_Tanne1** (schlanke Föhre), **SM_Tanne2** (grosse dunkle Fichte, mehr Etagen). ~150–230 Tris.
  - **Stämme**: verbreiterter Wurzelansatz unten, nach oben verjüngt, 6-seitig (nicht mehr röhrenförmig); `trunk(h, rb, rt)` = Fuss-Flare + 2 verjüngte Segmente.
  - Verteilung (Gewichte): Laub1 .30, Laub2 .20, Laub3 .28, Tanne1 .12, Tanne2 .10 → Geisshof 279/192/282/116/93 = 962. Je zufällig Grösse (h/Basishöhe) und Drehung. Ganzer Baum kollidiert.
  - Technik: BP_InstanzTraeger hat nur 2 HISM, darum **3 Träger-Actors** `Welt_Baeume_A/B/C` (6 Slots, 5 genutzt). Alte `SM_Laubbaum`/`SM_Nadelbaum` (2-Modell-Stand, Skript 113) sind ersetzt.
- **Schilf** (`Welt_Schilf`, `schilf_geisshof.json`, Skript `112_schilf.py`): **SM_Schilf** (~32 Tris) am Wassersaum + Moor. Geisshof: 3865, keine Kollision.
- **Büsche** (`Welt_Buesche`, `buesche_geisshof.json`, Skript `114/115`): **SM_Busch** (~80 Tris). ~50 Stück, halb Wassersaum, halb Wiese.
- Epic-Vorlagen: Engine liefert keine fertigen Bäume; Megascans/Fab gäbe es gratis, ist aber fotorealistisch/high-poly → passt nicht zum Low-Poly-Mobile-Look. Eigene Modelle bevorzugt.

## Strassen
- Quelle swissTLM3D (identify) → im Block 135 Linien; ganze Karte 2398 Linien (`strassen_karte.json`). Objektart 11 = 3.5 m, 15 = 2.5 m, 16 = 1.5 m (Annahme); im Korridor auch 9/10/20 (ungeprüft).
- In UE (Block): 804 «hart» (`M_Strasse_Hart`), 2678 «Weg» (`M_Strasse_Weg`), 10 cm dicke Quader, +3 cm über Boden. Reuss-Brücke der Gesamtkarte bei ca. E2670660 / N1241337.

## Auto
`Auto_01` aus 2 Quadern + 4 Zylindern, nicht fahrbar.

## Umgebung / Beleuchtung (Abendstimmung)
Warme goldene Stunde (Skripte 117/119/120):
- Sonne: Farbe ~(255,138,66), Intensität 5.0, Rotation (0, −2.5, 202), an Atmosphäre gekoppelt.
- SkyLight: Intensität 0.22.
- Globaler Nebel (`Nebel`): fog_density 0.0035, falloff 0.5, start_distance 1500, Volumetric Fog an, extinction_scale 0.5, scattering_distribution 0.45, warm.
- **Nebelschwaden** (`Schwaden_0..7`, LocalFogVolume): 8 Stück an feuchten Stellen, Skala ~12–22 × 2.5–4.5, extinction 0.05–0.11.
- Himmel/Wolken: siehe `wiki-06-himmel`.
- Lektion: LocalFogVolume-Skala wirkt gross (40–80 = Suppe). `spawn_actor_from_class` gibt bei LocalFogVolume/VolumetricCloud `None` → Actor über Vorher/Nachher-Diff fassen.

## UE-Projekteinstellungen
UE 5.8 (Launcher). `DefaultEngine.ini` auf Mobile: GI none, Nanite aus, Virtual Shadow Maps aus, Raytracing aus, statisches Licht an. `GameDefaultMap` zeigt noch auf OpenWorld-Vorlage.

## Screenshots ohne Claude-Fenster-Überlagerung
Kamera mit `92_ue_kamera.py` (`_log/kamera.json`), dann `HighResShot 1600x900` → `Sakura/Saved/Screenshots/WindowsEditor/`. Vor Editor-Python PIE (Alt+P) mit Escape beenden. Nach einem Import öffnet sich der Inhaltsbrowser und verdeckt das Cmd-Feld → schliessen.
