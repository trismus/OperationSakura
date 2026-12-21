# Reusstal: World-Partition-Streaming fürs iPad (Stand 30.11.2026, 07:50, in Arbeit)

Ziel: Das Reusstal läuft auf dem iPad. Heute wird die ganze Karte geladen (Streaming aus). Die App braucht beim ersten Bild über 5 GB, dann beendet iOS sie (Jetsam). Siehe `ipad-build`.

## Messung (Mac, `-game`, 30.11., 03:22)
- Prozess: Reusstal 11,4 GB, Brückenkopf 6,0 GB (Editor-Binary, darum mehr als auf dem iPad). Auf dem iPad läuft der Brückenkopf, das Reusstal nicht.
- `memreport -full`, Reusstal (vor `rt_leicht`): StaticMesh 557 MB, NavCollision 465 MB, BodySetup 451 MB, Texture2D 346 MB (14'591 Texturen, meist Landscape), Landscape-Kollision 92 MB, HISM 57 MB.
- Bestand: 891 Actors, 7'232 Landscape-Komponenten, 395'172 Instanzen (Schilf 112k, Busch 107k, Busch2 39k, Bäume 66k, Fern Lake 70k), Gebäude 5,4 Mio. Dreiecke, Strassen 2,2 Mio.
- Seit 30.11., 07:45 (andere Sitzung, `rt_leicht.sh`): Gebäude 1,77 Mio. Dreiecke, nur 1'316 begehbar; Strassen und Wasser ohne Navigationsdaten, Strassen ohne Kollision.
- Neu: Speicher-Log `SAKURA SPEICHER` (alle 0,5 s, nach 20 s alle 10 s) und `SAKURA BESTAND` in jedem Spiel (`SakuraSpeicher.*`). Option `?MemReport=<s>` schreibt nach s Sekunden ein memreport.

## Code (fertig, auf dem Mac gebaut, noch ohne Wirkung)
- `SakuraStreaming.*`: Streaming-Quellen für World Partition. Nur aktiv, wenn das Level streamt.
  - Spieler: Ladebereich über den PlayerController (`StreamingSourceShapes`). CVar `sakura.Stream.Spieler`: iPad 1,8 km, Desktop 15 km (= ganze Karte, Mac verhält sich wie heute).
  - KI-Figuren (nicht in Fahrzeugen): `sakura.Stream.KI` 500 m. Stehende Fahrzeuge: `sakura.Stream.Fahrzeug` 200 m. Besetzte Fahrzeuge und Helis: `sakura.Stream.Schnell` 900 m. Nahe Punkte werden zusammengelegt.
  - Squad-Starts bleiben während der ganzen Mission geladen (Nachschub).
- `ASakuraGameMode::StreamPrepare()` (in `ResolveStarts` vor `LoadMission`): Gebiete um alle Squad-Starts blockierend laden (`BlockTillLevelStreamingCompleted`), erst dann `SnapToGround` und Spawn. Log `SAKURA STREAMING: geladen in … s`.
- Sicherung: `_sicherung/Source_2026-11-30_vor_Streaming/`.

## Noch zu tun (Level)
1. `560_rt_streaming_info.py` (nur lesen) über `st_job.sh` / `_log/st_job.json` (eigener Stapel, stört `rt_job.json` nicht): Runtime-Hash, Grids (Zellgrösse, Ladebereich), Actors mit Bounds > 1 km. Gestartet 07:47, Ergebnis in `_log/rt_streaming_info.txt` (noch nicht gelesen, Mac danach offline).
2. Vegetation aufteilen: Bäume, Büsche, Schilf (`542`) und Fern Lake (`403`) liegen in wenigen Actors über die ganze Karte. So bleiben sie immer geladen. Auf Kacheln (500 m oder 1 km) verteilen.
3. Streaming an (`521_rt_streaming.py` mit `RT_STREAMING=1`), Zellgrösse prüfen.
4. Mac-Test (KI fern vom Spieler, Heli, Fahrzeuge), dann iPad-Build mit `ipad_build_rt.sh`, Speicher-Log lesen, Sperre in `SakuraMaps::IsAvailable` aufheben.

## Bekannte Grenzen auf dem iPad
- Zwischen zwei geladenen Gebieten kann Gelände fehlen. KI kann dann über weite Strecken «durch» Hügel sehen. Auf dem Mac nicht (ganze Karte geladen).
- Lampen, Türen usw. werden beim Start gezählt. Später nachgeladene fehlen in diesen Listen (Reusstal hat heute keine Lampen).

## Abstimmung mit anderen Sitzungen
- Nicht gleichzeitig mit `rt_job.sh` / `rt_leicht.sh` am Level `/Game/Reusstal` arbeiten und nicht bauen, während Commandlets laufen.
- 30.11., 07:4x: Hängendes Testfenster der Speichermessung (Prozess 20678, `-ExecCmds="memreport -full"` ohne Mission, seit 03:14 ohne Log) auf Christians Wunsch beendet. Danach lief `rt_leicht.sh` fertig (07:45).
