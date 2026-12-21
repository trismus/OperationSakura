# Operation Sakura

Taktischer Mil-Sim-Shooter im Stil von Operation Flashpoint. Solo-Projekt von Christian, entwickelt mit Claude.

**Stand: Release 0.2.11 (21.12.2026).** Server und Homepage sind online, der iPad-Build liegt auf TestFlight.
Der aktuelle Zustand steht in [STATUS.md](STATUS.md), die Versionsgeschichte in [CHANGELOG.md](CHANGELOG.md).

## Worum es geht

- Jahr 2030, nach dem Zusammenbruch der bekannten Weltordnung. Schauplatz ist die Schweiz, im Spiel nie namentlich genannt.
- Zwei Seiten: Regierungsmacht und Rebellen.
- Der Spieler führt ein Squad: Taktikkarte in Echtzeit, Befehle, jederzeit in jede Figur wechseln, dazu Shooter-Gameplay.
- Mehrspieler von Anfang an (2 bis 4 Spieler), Koop und PvP. Missionsplaner als fester Bestandteil.
- Zielgerät: iPad Air 5. Engine: Unreal Engine 5, Mobile-Renderer. Entwicklung auf MacBook Pro.

Das verbindliche Leitdokument ist das **[Gameplay-Manifest](docs/gameplay-manifest.md)**. Jede Änderung am Spiel wird dagegen geprüft.

## Karten

| Karte | Grösse | Inhalt |
|---|---|---|
| Geisshöfe | ca. 1 km² | Bauernhöfe, Reuss, Waldrand. Demo und Kampagnen-Akt 1 |
| Brückenkopf | ca. 4,5 × 2 km | Reuss-Bogen, Brücke, ARA, Rottenschwil, Unterlunkhofen |
| Reusstal | ca. 8,5 × 8 km | Ganzes Spielgebiet, World-Partition-Streaming |
| Dunkler Wald | Polygon | Wald, Höfe und Wege, 50 begehbare Häuser |

Das Gelände stammt aus swisstopo-Daten (swissALTI3D, swissTLM3D, swissimage), Raster aus 500-m-Kacheln (13 × 7).

## Was in diesem Repo liegt

| Ordner | Inhalt |
|---|---|
| `docs/` | Die gesamte Projektdokumentation, thematisch sortiert. Spiegel der Claude-Projektdokumente |
| `docs/releases/` | Release-Notizen pro Version |
| `docs/wiki/` | Das Entwickler-Wiki (Arbeitsweise, Skripte, Welt, offene Punkte) |
| `docs/archiv/` | Überholte Dokumente aus der Konzeptphase. Nur als Geschichte |
| `tools/` | Skripte für Gelände, Blender und Unreal |
| `Gelaende/` | Quelldaten und abgeleitete Kartendaten |
| `daten/` | Missions- und Kampagnendateien, Waffen- und Ausrüstungsdaten (JSON) |
| `server/` | Homepage, Web-Planer und Spielserver für zentralesakura.systems |

## Was nicht in diesem Repo liegt

Das Unreal-Projekt selbst (`Sakura/` mit Content und Assets) bleibt lokal. Grund: GitHub begrenzt Dateien
ausserhalb von Git LFS auf 100 MB, und das LFS-Kontingent von 10 GiB Speicher und 10 GiB Download pro Monat
reicht für ein UE-Projekt mit Meshy-Figuren, Landscapes und FBX-Dateien nicht.

Der MacBook Pro bleibt der Leitrechner für Unreal und die iOS-Builds. Ebenfalls draussen bleiben:
Build-Archive, Sicherungen (`_sicherung/`), Logdateien und alles mit Zugangsdaten.

## Von mehreren Rechnern arbeiten

Siehe [docs/arbeitsweise-repo.md](docs/arbeitsweise-repo.md). Kurzfassung: vor der Arbeit `git pull`,
nach der Arbeit `git commit` und `git push`. Mac und Windows-PC arbeiten an verschiedenen Ordnern,
damit es keine Konflikte gibt.

## Technik

- Engine: Unreal Engine 5 (Mobile-Renderer), C++, datengetrieben
- Server: Hostinger VPS (KVM 2, Ubuntu), Domain `zentralesakura.systems`, Statistiken unter `stats.`
- Verteilung: TestFlight
- Assets: eigene Blender-Modelle, Meshy, Mixamo, gekaufte DAZ3D-Assets mit gültiger Spiel-Lizenz

Kartengrundlage © swisstopo.
