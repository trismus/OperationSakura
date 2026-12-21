# Atmosphäre: Tageszeit und Wetter (21.11.2026)

Ersetzt die Himmels- und Lichteinstellungen aus `wiki-06-himmel` und `wiki-08-licht` zur Laufzeit. Das Level selbst ist unverändert, die Stimmung wird beim Start der Mission gesetzt.

## Warum es auf dem iPad schlecht aussah

Mit der Mobil-Vorschau am Mac nachgestellt (`-featureleveles31`):
- Der mobile Renderer zeichnet die `SkyAtmosphere` fast schwarz, nur ein heller Streifen am Horizont. Die Sonnen- und Mondscheibe fehlt ganz.
- Dadurch war auch das Himmelslicht dunkel: Schattenseiten und Boden schwarz.
- Die Nebelschwaden waren `LocalFogVolume`, also Kugeln (die «Halbkugeln»).

## Lösung: ein Akteur `ASakuraSky` (C++)

Nur Mittel, die Mac und iPad gleich darstellen. Mac-Bild und Mobil-Vorschau sehen jetzt gleich aus.

| Teil | Umsetzung |
|---|---|
| Himmel | Die Kuppel malt alles selbst (`M_SakuraHimmel`, deckend): Verlauf Horizont → Zenit, Scheibe und Schein von Sonne oder Mond, Sterne, ziehende Wolken. Die `SkyAtmosphere` ist ausgeblendet |
| Sonne / Mond | das eine Richtungslicht des Levels, Richtung aus Kompasswinkel und Höhe, eigene Farbe und Stärke |
| Umgebungslicht | `SkyLight` mit grauem Würfel der Engine, Farbe und Stärke je Stimmung. Keine Aufnahme der Szene nötig |
| Dunst / Nebel | `ExponentialHeightFog` mit fester Farbe. Bei Nebel liegt er als dichte Schicht auf Höhe des Flusses (3 m über dem Wasser) und wird nach oben dünner |
| Nebelbänke | 40 weiche, liegende Schleier (120–260 m breit, 26–46 m hoch) über der Reuss, drehen sich zur Kamera und ziehen flussaufwärts (2.6 m/s). Material `M_SakuraNebel`, blendet nah an der Kamera und am Boden weich aus |
| Alt | `LocalFogVolume` und `VolumetricCloud` werden im Spiel ausgeblendet |
| Belichtung | nachts −1.5 Blenden, damit die Automatik die Nacht nicht aufhellt |

Flusslinie: `SakuraFlussGeisshof.inl` (26 Punkte, aus der Wassermaske erzeugt). Flussaufwärts ist hier Osten (die Reuss fliesst nach Nordwesten); das ist aus der Geografie geschlossen, nicht gemessen.

## Die Stimmungen

Tageszeit und Wetter sind frei kombinierbar (4 × 3).

| Tageszeit | Licht |
|---|---|
| Morgen | Sonne tief im Osten (10°), warm |
| Mittag | Sonne hoch im Süden (57°), heller blauer Himmel |
| Abend | Sonne tief im Westen (5°), orange, Himmel von Orange nach Dunkelblau |
| Nacht | Mond im Südosten (38°), bläulich, Sterne mit Milchstrassenband |

| Wetter | Wirkung |
|---|---|
| Klar | keine Wolken, leichter Dunst |
| Wolken | Quellwolken aus `T_Wolken`, Farbe von der Tageszeit (abends orange mit violetten Schatten) |
| Nebel | dichte Bank im Flusstal, ziehende Schleier, Himmel milchig, Sonne nur als heller Fleck |

Christians vier Wunschstimmungen: Morgen + Nebel, Mittag + Klar, Abend + Wolken, Nacht + Klar.

Alle Zahlen stehen in `MakeMood()` in `SakuraSky.cpp`.

## Mission und Planer

- Missionsdatei: `"umgebung": {"zeit": "morgen|mittag|abend|nacht", "wetter": "klar|wolken|nebel"}`. Fehlt der Block: Mittag, klar.
- Missionsplaner: neuer Abschnitt «UMGEBUNG» mit vier Knöpfen für die Tageszeit und drei für das Wetter. **Gebaut, aber noch nicht im Planer angeschaut.**
- `geisshof_halten` steht jetzt auf Morgen + Nebel. Das Hauptmenü zeigt Abend + Wolken.
- Zum Ausprobieren ohne Datei: Start mit `?Zeit=abend?Wetter=wolken`.

## Fotohilfe

`Sakura/foto_lauf.sh` startet das Spiel je Stimmung, macht ein Bild nach `Sakura/Saved/Fotos` und beendet es. Im Spiel dafür: `?Foto=<Name>`, `?FotoBlick=<Yaw>,<Pitch>`, `?FotoOrt=<x>,<y>,<z>`. Mit `mobil` läuft es in der Mobil-Vorschau. So lässt sich das iPad-Bild am Mac prüfen, ohne jedes Mal aufs Gerät zu bauen.

## Skripte und Assets

- `230_atmosphaere_daten.py`: `T_Sterne.png`, `T_Nebelballen.png`, Flusslinie.
- `231_atmosphaere_assets.py`: importiert die Texturen, baut `M_SakuraHimmel` und `M_SakuraNebel`. Läuft ohne Fenster über `UnrealEditor-Cmd … -run=pythonscript`.
- Sicherung vorher: `_sicherung/Source_2026-11-21_vor_Atmosphaere`.

## Offen

- Auf dem echten iPad noch nicht angeschaut, nur in der Mobil-Vorschau.
- Die Wolken sind eine flache Textur: sie wirken von unten wie Fetzen, nicht wie aufgetürmte Kumulus. Echte Quellwolken brauchen eigene Wolkenkörper oder eine bessere Textur.
- Nebel schränkt nur die Sicht des Spielers ein. Die KI sieht bei Nebel und Nacht gleich weit wie am Tag.
- Kein Übergang: die Stimmung steht für die ganze Mission, die Zeit läuft nicht.
- Im Briefing werden Zeit und Wetter noch nicht angezeigt.
- Nachts gibt es keine Lampen, und der Mond hat keine Phasen.
- Mehrspieler: der Akteur wird nur auf dem Host erzeugt.
- Regen, Wind und Schnee fehlen.
