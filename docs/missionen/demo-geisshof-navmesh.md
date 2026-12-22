# Demo «Geisshof»: NavMesh zur Laufzeit (17.11.2026)

Die KI läuft jetzt auf Pfaden über ein NavMesh. Es wird **beim Matchstart im Code** aufgebaut, im Level selbst liegt nichts. Gemessen im Lauf von 17:53: alle 11 KI-Figuren «Pfad läuft», 0 Fehlversuche, 32'448 Kacheln, erster Gefallener nach 83 s.

## Aufbau
| Baustein | Wo | Was |
|---|---|---|
| Config | `DefaultEngine.ini` | `[/Script/NavigationSystem.RecastNavMesh] RuntimeGeneration=Dynamic`; `[/Script/NavigationSystem.NavigationSystemV1] bGenerateNavigationOnlyAroundNavigationInvokers=True` |
| Modul | `OperationSakura.Build.cs` | Abhängigkeit `NavigationSystem` |
| Invoker | `ASakuraCharacter` | `UNavigationInvokerComponent`, Radien 40 m (erzeugen) / 60 m (entfernen). NavMesh existiert nur rund um die Figuren |
| NavMesh-Actor | `ASakuraGameMode::SetupMatch` | `ARecastNavMesh` wird direkt gespawnt, falls keines existiert |
| Baubereich | `ASakuraGameMode::SetupMatch` | `ANavMeshBoundsVolume` zur Laufzeit, Bounds von Hand gesetzt: X −176000…−74000, Y −76000…26000, Z −20000…0 (ganzer Geisshof-Block), danach `OnNavigationBoundsUpdated` |
| Bewegung | `ASakuraAIController::MoveOnNavMesh` | `MoveToLocation`; Ziele weiter als 30 m werden in Etappen angelaufen (Zwischenziel aufs NavMesh projiziert). Schlägt ein Pfad fehl, 2 s Fühler-Umgehung als Rückfall |

## Was nicht funktioniert hat (damit es niemand nochmals probiert)
- `bAutoCreateNavigationData` allein legt in PIE **kein** NavMesh an, wenn das Level kein NavMeshBoundsVolume hat.
- `UNavigationSystemV1::Build()` in `BeginPlay` meldet «navigation build is locked» und legt nichts an.
- `bWholeWorldNavigable=True` in der ini hatte keine Wirkung (`IsThereAnywhereToBuildNavigation()` blieb false). Erst das Volumen brachte «baubar=1».
- Ziele ausserhalb des Invoker-Radius lassen sich nicht aufs NavMesh projizieren → Pfad schlägt fehl. Darum die Etappen.

## Grenzen
- Der Baubereich ist auf den Geisshof-Block **fest verdrahtet**. Für die ganze Karte (wiki-05) muss er aus dem Landscape gerechnet oder als Volumen ins Level gelegt werden.
- Das Volumen ohne echte Brush-Geometrie ist ein Trick. Sauberer: NavMeshBoundsVolume im Editor ins Level legen und speichern, dann fällt der Laufzeit-Teil weg.
- Bäume/Häuser kommen aus `BP_InstanzTraeger`: ob jede Instanz das NavMesh ausschneidet, ist nicht einzeln geprüft (die Figuren kamen im Test an).
- Kosten auf dem iPad (dynamische Erzeugung um 12 Invoker) nicht gemessen.

## Diagnose
Im Log (`Saved\Logs\Sakura.log`): `SAKURA NAV` (Anlegen, erster Pfad je Figur) und `SAKURA NAVDIAG` (alle 5 s, 6×: Kacheln, baubar, Start auf NavMesh). Später entfernen.
