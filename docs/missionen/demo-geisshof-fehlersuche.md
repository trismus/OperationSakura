# Demo «Geisshof»: Fehlersuche 17.11.2026 (Stand 17:15)

Ergänzt `demo-geisshof-umsetzung`. Hält fest, was beim ersten Lauf im Level `Geisshöfe` schiefging, woran es lag und was offen ist.

## Stand: das Demo ist spielbar
Alt+P im Level `Geisshöfe`. Die Rebellen starten beim Hof, das Regierungs-Squad findet den Weg zum Hof, es kommt zum Gefecht, Treffer und Tod funktionieren, das Match endet mit Ergebnis. Zwei Läufe im Log (`Saved\Logs\Sakura.log`, Zeilen `SAKURA TREFFER / GEFALLEN / MATCHENDE`):
- Lauf 1: Regierung gewinnt nach 65 s (Rebellen 0, Regierung 2).
- Lauf 2: erster Kontakt nach rund 55 s, Regierung gewinnt nach 85 s (Rebellen 0, Regierung 5).

## Gefundene Ursachen und Korrekturen
| Symptom | Ursache | Korrektur |
|---|---|---|
| Bild komplett grün, Figur fällt endlos | PIE spawnt den Spieler an der Editor-Kamera, nicht am PlayerStart | `SpawnSquad` setzt den Teamleiter beim Matchstart hart auf den Rebellen-Start |
| Figuren stehen 14 m über dem Boden | Bodenstrahl traf Baumkronen/Dächer (`BP_InstanzTraeger`) | `SnapToGround` ignoriert Treffer, die kein Gelände sind, und tastet weiter bis zum Landscape |
| Figur bewegt sich keinen Zentimeter, KI fällt durchs Gelände | **`WolkenKuppel`** (Kugel, Skalierung 5000) hatte Kollision «Default» | Im Level: Kollisionsvorgaben = **NoCollision**, gespeichert |
| Start mitten in Bäumen | `Start_Rebellen` liegt im Wald | GameMode: `bRebelsStartAtFarm = true`, `FarmStart = (−134000, −51900, −11850)`, dazu `FindFreeSpot` |
| Szene fast schwarz | `r.AllowStaticLighting=True`, nie Licht gebaut; Gebäude im Gegenlicht | `r.AllowStaticLighting=False`; GameMode verstärkt das Himmelslicht zur Laufzeit (`TestSkyLightBoost = 4`) |
| Kein Feindkontakt, KI klebt an Wänden | KI lief stur geradeaus (kein NavMesh), Gegner blieb am Zielpunkt stehen | `SakuraAIController`: Fühler-Umgehung (Kapsel-Sweep voraus, Ausweichwinkel 35–140°, Seite 1,5 s merken) und Suchroute Zielpunkt ↔ Start der Gegenseite |

Merksatz: **Himmelskuppeln und andere reine Deko-Meshes immer auf NoCollision.**

## Beobachtungen aus den Läufen (Balance)
- **Die Rebellen verlieren deutlich** (0:2 und 0:5). Gründe, soweit sichtbar: Die Rebellen-KI folgt nur dem Teamleiter und greift nicht selbst an, der Spieler stand im Test weitgehend still, und der Scharfschütze der Regierung tötet mit einem Treffer (100 Schaden).
- Die Gefechte sind sehr kurz: vier Rebellen fallen innert 4 Sekunden.
- Hof-Start: Rebellen direkt am Hof, Regierung rund 380 m entfernt. Fairness neu rechnen.

## Offen
1. Balance: Schaden, Streuung, Reaktionszeit; Rebellen-KI soll selbst Deckung suchen und kämpfen.
2. Bild hat einen starken Blaustich (Himmelslicht ×4 ist ein Testwert). Sonnenstand/Licht im Level sauber einstellen.
3. Die Umgehung ist eine Notlösung. Für Wege um ganze Gebäudegruppen braucht es NavMesh + `MoveTo`.
4. `Start_Rebellen` im Level steht weiterhin im Wald; der Hof-Start gilt nur über den GameMode-Schalter.
5. Siegmeldung im HUD am Bildschirm noch nicht selbst gesehen (im Log bestätigt).
6. Debug-Logs (`SAKURA …`) und Schuss-Debuglinien später entfernen.

## Arbeitsweise (bewährt)
- Bauen: `Sakura\build_sakura.bat` doppelklicken (beendet Editor und Live Coding **ohne zu speichern**, schreibt `build_log.txt`).
- Messen statt raten: Werte während der Eingabe ins Log schreiben. HUD-Werte nach dem Loslassen der Taste sind irreführend.
- Änderungen über das Unreal-MCP (`set_actor_transform`) markieren das Level nicht als geändert und gehen beim Neustart verloren.
- Nach GPU-Treiber-Update neu starten, sonst findet Unreal keine Grafikkarte.
