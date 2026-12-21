# Karte, Wasser und längeres Demo-Szenario (Stand 20.11.2026)

Umsetzung des Wunsches: taktische Karte ins Spiel, Demo zeitlich verlängern, Regierung startet auf der anderen Seite der Reuss, der Fluss bekommt Wasser. Ergänzt `taktik-umsetzung.md` (Schnellbefehle) und `taktik-befehle-und-karte.md` (Entwurf).

## Was jetzt im Spiel ist

| Thema | Stand |
|---|---|
| Karte | Taste **M** öffnet/schliesst. Luftbild des 1×1-km-Blocks mit 100-m-Raster, eigene Figuren mit Nummer, Name, Blickrichtung und Befehlslinie. Gegner werden nicht angezeigt. |
| Befehle auf der Karte | Klick auf eine eigene Figur = an-/abwählen. Klick ins Gelände = «Bewegen» für die Auswahl. 1–6 / 0, H (halten), F (zu mir) funktionieren weiter. |
| Karte ist ein Tablet in der Welt | Das Spiel läuft weiter, der Spieler kniet beim Öffnen und bleibt verwundbar. |
| Planungsphase | 120 s (vorher 8 s). Befehle werden schon in der Planung ausgeführt. |
| Zeitlimit | 30 min (vorher 15). |
| Start Regierung | Südlich der Reuss, UE (−115476, 397), Blick Richtung Hof. Luftlinie zum Hof ca. 560 m. |
| Wasser | Fläche `Reuss_Wasser` über allen Wasserflächen des Blocks (Reuss, Altarm, Weiher), Material `M_Wasser` mit zwei wandernden Wellen-Normalmaps. |
| Flussquerung | Waten. Im Wasser: nur stehen, 45 % Tempo, kein Sprint, Figur und Kamera 55 cm tiefer. |

## Gemessen im Test (Play im Editor)

- Karte: Position der Figuren stimmt mit dem Luftbild überein (Start beim Hof), Klickbefehl an alle → Figuren laufen zum Punkt und gehen in Stellung (MG/Scharfschütze liegen, Rest kniet).
- Regierung: steht während der Planung, läuft danach los, erreicht das Südufer ca. 50 s nach Start, watet mit ~200 cm/s (statt 450) und ist ca. 1 min 45 s nach Start am Nordufer.
- Erster Kontakt ca. 2 min nach Ende der Planung – zusammen mit der Planung also rund 4 min Vorlauf.
- Im Testlauf verlor der in die Senke am Weiher befohlene Trupp 3 Mann ohne Verluste der Regierung. Balance ist noch nicht angeschaut.

## Nicht geprüft

- Klick-Auswahl einzelner Figuren auf der Karte, H/F bei offener Karte.
- Wasser aus der Spielersicht (Kamera-Absenkung, Figur im Wasser), Schüsse übers Wasser.
- Mehrspieler und iPad (Karte braucht dort Touch-Bedienung).

## Bekannte Schwächen

- HUD-Schrift auf der Karte und in der Squad-Liste ist klein.
- Der Zielpunkt der Regierung (`Objective`) ist die Mitte zwischen beiden Starts und liegt jetzt am Fluss; die KI läuft von dort weiter zum Hof. Funktioniert, ein eigener Zielpunkt beim Hof wäre sauberer.
- Das Flussbett ist im Höhenmodell flach auf Wasserspiegelhöhe; die Tiefe ist nur gespielt (Figur wird abgesenkt). Keine Strömung, kein Schwimmen, keine Furt/Brücke.
- Wasser spiegelt nur über Material (Mobile Forward), keine echte Reflexion der Ufer.

## Technik

**Code** (`Sakura/Source/OperationSakura`, Sicherung `_sicherung/Source_2026-11-20_vor_Karte`):
- `SakuraPlayerController`: `ToggleMap`, `MapClick`, `GetMapRect`, `WorldToMap`; Kartenausschnitt = Landscape-Block (`MapOriginX −175000`, `MapOriginY −75000`, `MapWorldSize 100000`).
- `SakuraHUD::DrawTacticalMap` zeichnet `/Game/Sakura/World/Textures/T_Geisshof_Luftbild`.
- `SakuraCharacter::UpdateWater`: Strahl nach unten auf Kanal «Wasser», alle 0.2 s; `WaterSpeedFactor 0.45`, `WaterSink 55`.
- `SakuraGameMode.h`: `PlanningSeconds 120`, `TimeLimitSeconds 1800`.

**Konfiguration**:
- `DefaultInput.ini`: `ToggleMap = M`.
- `DefaultEngine.ini`: Trace-Kanal `ECC_GameTraceChannel2` «Wasser» (Standard Ignore) und Kollisionsprofil «Wasser» (alles Ignore, nur Kanal Wasser Block). Die Wasserfläche blockiert damit weder Figuren noch Schüsse noch Navigation.

**Assets**:
- Quelle `Gelaende/export/assets/wasser/` (`SM_Wasser_Geisshof.fbx`, `T_Wasser_N.png`, `wasser_info.json`), erzeugt aus `layer_wasser.png` + Höhenmodell; Fläche je Gewässer flach, 8 cm über dem Spiegel (Reuss z −11990).
- In UE: `/Game/Sakura/World/Meshes/SM_Wasser_Geisshof`, `/Game/Sakura/World/Textures/T_Wasser_N`, `/Game/Sakura/World/Materials/M_Wasser`; Actor `Reuss_Wasser` bei (−175000, −75000, 0), Tag `Wasser`.

**Skripte** (`Gelaende/scripts`):
- `190_wasser_szenario.py` – Import, Material, Actor, Start der Regierung verschieben, Level speichern (wiederholbar).
- `191_kamera.py x y z pitch yaw` – Editor-Kamera setzen.
- `192_pie_info.py` – während Play Positionen/Haltung/Befehl/Leben aller Figuren nach `_log/pie_info.txt`.

## Gelernt (Arbeitsweise)

- Game-Trace-Kanäle sind in UE-Python nicht als Enum vorhanden → Kollision über ein Profil in der ini setzen (`set_collision_profile_name`).
- Ein Python-Skript, das mit Fehler abbricht, kann beim nächsten Autosave den Editor abstürzen lassen (Python-GC). Skripte in `main()` kapseln und am Ende `gc.collect()`.
- Bauen und Editor starten geht ohne Editor über Blender-Python (`subprocess`): `Build.sh OperationSakuraEditor Mac Development -Project=…` und danach `open -n -a UnrealEditor.app --args <Sakura.uproject> /Game/Geisshöfe`. So erscheint kein «Convert Project»-Dialog und das Level ist direkt offen. Bei geschlossenem Editor stimmt auch `UnrealEditor.modules` automatisch.
