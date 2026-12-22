# Haltungen: Umsetzung im Code (19.11.2026)

Ergänzt `haltungen-und-posen` (Definition). Stand: Stehen, Knien, Liegen und Sprint laufen im Spiel, **Knien und Liegen noch mit Platzhalter-Lage statt Animation**.

## Stand
- Im Play als Rabe geprüft: C → kniet, C → liegt, X X → steht wieder. Kapsel, Kamera und Figur folgen.
- Nicht geprüft: Sprint, Schuss-Sperre beim Wechsel, Streuung je Haltung, Haltungswahl der KI im Gefecht, Aufstehen unter einem Hindernis, Mehrspieler.

## Tasten (`Config/DefaultInput.ini`)
| Taste | Aktion |
|---|---|
| C | eine Haltung tiefer (Stehen → Knien → Liegen) |
| X | eine Haltung höher |
| Shift links (halten) | Sprint, nur im Stehen, ohne Schiessen |

## Code (`Source/OperationSakura`)
- `SakuraTypes.h`: `ESakuraStance { Stehen, Knien, Liegen }`, `SakuraStanceName()`.
- `ASakuraCharacter`: `Stance` und `bSprinting` repliziert. `SetStance()` läuft über den Server (`Server_SetStance`), Aufstehen nur, wenn die grössere Kapsel Platz hat (`CanStandUpTo`). `ApplyStance()` setzt Kapselhöhe, verschiebt die Figur so, dass die Füsse am Boden bleiben, und stellt Tempo, Kamera und Mesh-Lage ein.
- Werte (alle `EditAnywhere`, Kategorie «Sakura|Haltung»):

| | Stehen | Knien | Liegen |
|---|---|---|---|
| Kapsel-Halbhöhe | 88 | 60 | 34 |
| Tempo cm/s | 450 (Sprint 700) | 200 | 90 |
| Streuungsfaktor | 1,0 | 0,6 | 0,35 |
| Augenhöhe über Boden | 156 | 100 | 30 |
| Mündung über Boden | 138 | 85 | 39 |

- In Bewegung Streuung × 1,8. Haltungswechsel sperrt den Schuss für 0,6 s. Im Sprint kein Schuss.
- KI (`SakuraAIController`): Gegner näher als 50 m → Scharfschütze und MG liegen, alle anderen knien. Weiter weg oder 4 s ohne Kontakt → stehen.
- HUD zeigt die Haltung und die neuen Tasten.
- `TestSkyLightBoost` steht im C++ jetzt auf 1 (siehe `wiki-08-licht`). Die GameMode-Überschreibung `GM_SakuraDemo` im Level ist damit nicht mehr nötig, schadet aber nicht.

## Animationen: Steckplätze
`SetupFigure()` lädt diese vier Clips, falls vorhanden. Sobald sie existieren, verschwinden die Platzhalter von selbst:
- `/Game/Sakura/Anims/A_Knien_Idle`
- `/Game/Sakura/Anims/A_Knien_Gehen`
- `/Game/Sakura/Anims/A_Liegen_Idle`
- `/Game/Sakura/Anims/A_Liegen_Robben`

Die Clips müssen auf `SK_Mannequin` liegen. Platzhalter bis dahin: Knien = Figur 45 cm abgesenkt (Beine im Boden), Liegen = Steh-Pose flach auf den Bauch gedreht.

## Bauen auf dem Mac
- `Sakura/build_sakura_mac.sh` ruft `Build.sh OperationSakuraEditor Mac Development` auf, Protokoll in `build_log_mac.txt` (Zeile `SAKURA_BUILD_RESULT: 0` = Erfolg). Start aus dem Editor: `py ".../Gelaende/scripts/170_build_mac.py"`.
- Der Build läuft auch bei offenem Editor durch und erzeugt dann `libUnrealEditor-OperationSakura-0001.dylib`. Das neue Modul ist erst **nach einem Editor-Neustart** aktiv. `pkill` beendet den Editor nicht.
- Neustart: `171_neustart.py` beendet den Editor sauber. Das automatische Wiederöffnen hat nicht funktioniert; Projekt von Hand öffnen.
- Beim Öffnen erscheint «Convert Project», weil die `EngineAssociation` in `Sakura.uproject` noch vom Windows-PC stammt. **More Options → Skip conversion** wählen, nicht «Open a copy». Dauerhaft lösen: Engine-Zuordnung auf dem Mac neu setzen.
- Der Editor startet im Vorlagen-Level; `172_level.py` lädt `Geisshöfe`. Dauerhaft: `GameDefaultMap`/`EditorStartupMap` auf `Geisshöfe` stellen.
- Sicherung des Codes vor dem Umbau: `~/Documents/Operation Sakura/_sicherung/Source_2026-11-19`.

## Offen
- Animationen für Knien und Liegen holen und retargeten (Mixamo oder Pack), dann Animation Blueprint für Übergänge.
- Liegen: Figur am Hang ausrichten; Trefferfläche ist nur die kleine Kapsel, der liegende Körper ragt darüber hinaus.
- Kapselwechsel läuft nicht über die Bewegungs-Vorhersage von Unreal. Im Mehrspieler kann es beim Wechsel kurz rucken.
- Sprint-Animation und Waffe gesenkt fehlen.
- Touch-Tasten fürs iPad.
