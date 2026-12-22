# Demo «Geisshof»: Umsetzung in UE 5.8 (Stand 17.11.2026 14:10, v0.3)

Erster spielbarer Prototyp nach `demo-szenario-geisshof`. Der Code liegt in `Documents\OperationSakura\Sakura\Source\OperationSakura`.

**Status (v0.3): kompiliert und läuft im Editor (PIE).** Der Erststart im Level `Geisshöfe` mit `SakuraGameMode` zeigt das HUD: «Rebellen: 6, Regierung: 6», Zeit 14:54, «Teamleiter Leben: 100». Die Squads werden gespawnt (Actor-Zahl im Level stieg von 23 auf 55).

**Offen:** Die Viewport-Ansicht war beim Test **komplett grün** (Spieler-Kamera und danach auch der Editor-Viewport, in Unlit sind nur Wolken-Texturen der Wolkenkuppel zu sehen). Vermutlich sitzt die Kamera in der riesigen `WolkenKuppel` (Kugel, Skalierung 5000) oder auf falscher Höhe. Noch nicht untersucht. Ebenfalls ungeprüft: Bewegung der KI, Treffer, Siegmeldung.

## Was beim Build zu korrigieren war
- `Role` in `ASakuraCharacter` kollidiert mit `AActor::Role` → umbenannt in `SquadRole`.
- `TArray<T*>::Sort` übergibt dem Prädikat **Referenzen**, nicht Zeiger (in `SakuraGameMode::ResolveStarts` und `SakuraPlayerController::SwitchToNextAlive` angepasst).
- Danach: `Result: Succeeded`, DLL vom 17.11. 13:01.

## Wie gebaut wird (Workaround ohne Terminal)
Computer Use darf in Explorer/Terminal nicht tippen. Darum liegt im Projektordner `Sakura\build_sakura.bat`. Sie ruft `Build.bat OperationSakuraEditor Win64 Development` auf und schreibt die Ausgabe nach `Sakura\build_log.txt`. Doppelklick im Explorer startet den Build (Editor vorher schliessen), das Log lässt sich aus der Linux-Umgebung lesen. Live Coding (Strg+Alt+F11) schlug fehl, weil die Fehlermeldungen nur in der Live-Coding-Konsole stehen.

## Was das Demo kann
- Zwei Squads à 6 (Rebellen = Team 0, Regierungsmacht = Team 1), Rollen aus `squad-design`: Teamleiter, Schütze, MG-Schütze, Scharfschütze, Sanitäter, Spezialist.
- Du führst den Teamleiter der Rebellen (Ego-Perspektive), die fünf anderen sind KI und folgen dir.
- **Last Man Standing:** kein Respawn, Sieg wenn das gegnerische Squad ausgeschaltet ist, Unentschieden nach 15 Minuten, 8 Sekunden Planung vor dem Start (KI steht still).
- **Teamwechsel** mit Tab, automatischer Wechsel 1,5 s nach dem Fall der eigenen Figur.
- Hitscan auf dem Server (Trace-Kanal «Weapon»). MG schnell und schwach, Scharfschütze langsam und tödlich (ein Treffer), sonst drei Treffer.
- Gegner-KI: Sichtfeld (70°, 80 m) mit Sichtlinie, hört bis 15 m, Reaktionszeit 0,5 s, geht auf die letzte bekannte Position, weicht seitwärts aus. **Ohne NavMesh**, bleibt an Hindernissen hängen.
- Einfaches HUD: Fadenkreuz, Squad-Stand, Rolle und Leben, Zeit, Ergebnis.

## Gelände: Level «Geisshöfe» oder Test-Arena
- **Im Level `Geisshöfe`** liest der GameMode die Startpunkte aus den **PlayerStart-Actors** (mit «Rebell»/«Regier» in Tag oder Label, sonst nach Name sortiert). Zielpunkt ist die Mitte. Die Squads werden auf den Boden gesetzt (Strahl nach unten).
- **In einem leeren Level** ohne PlayerStarts baut er zur Laufzeit eine Test-Arena. Nur Notnagel.
- Schalter am GameMode: `bUseLevelStarts`, `bBuildTestArena`.
- Abstand der beiden Starts: ca. 720 m, die KI sieht 80 m weit.
- **Level-Einstellung:** Der GameMode-Override `GM_Sakura` wurde in den Welteinstellungen von `Geisshöfe` **auf «None» gesetzt** und das Level gespeichert. Es gilt jetzt `GlobalDefaultGameMode=SakuraGameMode` aus der `DefaultEngine.ini`. Zum Zurückwechseln auf die ArchVis-Figur den Override wieder auf `GM_Sakura` stellen.

## Steuerung
WASD bewegen, Maus zielen, linke Maustaste feuern, Tab Einheit wechseln.

## Dateien
| Datei | Aufgabe |
|---|---|
| `SakuraTypes.h` | Enums: Rollen, Phase, Ergebnis |
| `SakuraCharacter` | Soldat: Bewegung, Waffe, Schaden, Tod, Teamfarbe (Zylinder-Platzhalter) |
| `SakuraAIController` | Squad- und Gegner-KI |
| `SakuraPlayerController` | Teamwechsel (Server-RPC) |
| `SakuraGameMode` | Regeln, Squads, Siegbedingung, Startpunkte, Test-Arena |
| `SakuraHUD` | Debug-HUD |

Config: `GlobalDefaultGameMode=/Script/OperationSakura.SakuraGameMode`, Achsen/Aktionen in `DefaultInput.ini`, Build.cs um `AIModule`, `GameplayTasks`, `NetCore` ergänzt. Backups: `Saved\ConfigBackup_20261117\`.

## Nächste Schritte
1. **Grüne Ansicht klären:** Kamera-Position der Spielerfigur loggen (Pawn-Ort, PlayerStart-Ort, Landscape-Höhe), Verdacht `WolkenKuppel` prüfen (Sichtbarkeit/Kollision, Kamera ausserhalb der Kuppel).
2. Playtest: Spawn auf dem Boden? KI bewegt sich? Treffer? Siegmeldung?
3. PlayerStarts «Rebellen»/«Regierung» benennen.
4. Werte abstimmen (Schaden, Feuerrate, Streuung, KI-Reaktion).
5. NavMesh und KI-Bewegung mit `MoveTo`.
6. Taktikkarte (UMG), Verwundung und Sanitäter, Zonenschrumpfen, iPad-Test.

## Bewusst noch nicht drin
Taktikkarte und Befehle, Verwundung/Sanitäter, Zonenschrumpfen, NavMesh, State Tree/AI Perception, Multiplayer-Test, Animationen/Waffenmodelle/Sounds, iPad-Touch-Steuerung.

## Risiken
- Materialparameter «Color» der Basis-Shapes: fehlt er, bleiben die Figuren weiss/grau.
- Shader-Neukompilierung beim ersten Start nach den Renderer-Änderungen.
