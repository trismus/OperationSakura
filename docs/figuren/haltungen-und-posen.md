# Haltungen und Posen (Entwurf v0.1, 19.11.2026)

Legt fest, welche Posen eine Figur einnehmen kann. Vorbild Operation Flashpoint. Entscheid Christian: **Liegen gehört zwingend dazu, schon im Demo.** Die Werte in den Tabellen sind Vorschläge und noch nicht abgestimmt.

## Grundhaltungen
| Haltung | Bewegung | Tempo | Sichtbarkeit | Treffgenauigkeit |
|---|---|---|---|---|
| Stehen | Gehen, Laufen, Sprint | hoch | hoch | tief, im Laufen sehr tief |
| Knien | geducktes Gehen | mittel | mittel | mittel |
| Liegen | Robben | sehr tief | tief | hoch |

- Sprint nur im Stehen, mit gesenkter Waffe, ohne Schiessen (Design Pillar «nicht zu hektisch»: wer rennt, kämpft nicht).
- Wechsel nur zwischen Nachbarn in einem Schritt: Stehen ↔ Knien ↔ Liegen. Stehen → Liegen läuft über Knien oder als eigener Hechtsprung (offen).
- Der Haltungswechsel kostet Zeit. Während des Wechsels kann die Figur nicht schiessen.

## Waffenzustand (in jeder Haltung)
- **Gesenkt:** Marsch und Sprint, schneller, Schiessen erst nach kurzer Verzögerung.
- **Im Anschlag:** langsamer, schussbereit (entspricht heute `MF_Rifle_Idle_ADS`).

## Sonderzustände
- Schiessen und Nachladen in allen drei Haltungen
- Werfen (Granate, Rauch, Molotow) im Stehen und Knien
- Verwundet am Boden (kampfunfähig, wartet auf Sanitäter), gefallen
- Verarzten: Sanitäter kniet beim Verwundeten
- MG aufgelegt im Liegen (Kessel, Moser)

## Befehle an die KI (Taktikkarte)
Pro Mitglied oder Gruppe: **Haltung frei / Stehen / Knien / Liegen.** Bei «frei» wählt die KI nach Rolle und Lage, z. B. Scharfschütze liegt, Schütze kniet hinter Deckung, im Marsch stehen alle.

## Was vorhanden ist
Mannequin-Paket (`/Game/Characters/Mannequins/Anims/Rifle`), alles im Stehen: Idle im Anschlag, Walk und Jog in 8 Richtungen, Fire, Reload, Equip, HitReact, Jump, Aim-Offset; dazu `Death/MM_Death_Front_01`. Seit 19.11. spielen alle zwölf Figuren diese Clips direkt (siehe `squad-charaktere-animation`).

## Was fehlt
| Bedarf | Clips (Minimum) |
|---|---|
| Stehen, Waffe gesenkt | Idle, Gehen, Laufen, Sprint |
| Knien | Idle (gesenkt, Anschlag), geducktes Gehen 4 Richtungen, Schiessen, Nachladen, Übergänge Stehen ↔ Knien |
| Liegen | Idle (Anschlag), Robben vor/zurück/seitwärts, Drehen am Ort, Schiessen, Nachladen, Übergänge Knien ↔ Liegen |
| Sonder | Werfen, Verwundet am Boden, Verarzten, Tod aus Knien und Liegen |

## Quellen für die fehlenden Animationen (Stand Recherche 19.11.2026)
- **Mixamo (Adobe):** kostenlos, auch für kommerzielle Spiele. Bedingung: Die Dateien müssen im Spiel eingebaut sein und dürfen nicht als Rohdateien weitergegeben werden. Eigenes Skelett, braucht einmalig einen Retargeter Mixamo → Mannequin. Ob das Sortiment Liegen/Robben mit Gewehr vollständig abdeckt, ist noch nicht geprüft.
- **Fab, Knien:** Packs direkt auf dem UE5-Skelett, z. B. «Crouch Rifle Animation» von Gamma Studio (113 Sequenzen, Gehen und Jog geduckt in 8 Richtungen, ADS, Übergänge Stehen ↔ Knien, Treffer). Preis nicht geprüft.
- **Fab/Marketplace, Liegen:** «Prone Animation Pack» (48 Animationen, Root Motion, IK-Bones). Der Eintrag stammt aus dem alten Marketplace; Verfügbarkeit auf Fab, Skelett-Version und Preis nicht geprüft.
- **Lyra Starter Game (Epic, kostenlos):** hat Knien, laut Forum kein Liegen.

Empfehlung: zuerst Mixamo für einen spielbaren Stand aller drei Haltungen (kostet nichts), danach gezielt ein Pack kaufen, wo die Qualität nicht reicht.

## Technik
- **Animation Blueprint** statt `AnimationSingleNode`: Zustandsmaschine Haltung × Bewegung, Überblenden, Aim-Offset, Oberkörper-Layer für Schiessen und Nachladen.
- **C++ (`ASakuraCharacter`):** Haltung als replizierter Zustand, Kapselhöhe und Kamerahöhe pro Haltung, Tempo und Streuung pro Haltung. Unreal kennt Knien (`Crouch`) von Haus aus, **Liegen nicht**: braucht eigene Kapsel-Logik (liegende Figur ist länger als die Kapsel breit) und Anpassung an die Hangneigung.
- **KI:** Haltungswahl in `SakuraAIController`, Befehl «Haltung» von der Taktikkarte.
- **iPad:** Tasten für Haltung hoch/runter auf dem Touch-HUD.

## Offen
- Hechtsprung Stehen → Liegen ja/nein
- Lehnen um Ecken (links/rechts) ja/nein
- Zahlenwerte: Tempo, Streuung, Sichtbarkeit, Dauer der Wechsel
- Liegen im Wasser und Moor (Geisshof): erlaubt, verlangsamt oder gesperrt
- Reihenfolge der Umsetzung
