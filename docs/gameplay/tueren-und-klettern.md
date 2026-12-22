# Türen und Klettern – Brückenkopf (Stand 23.11.2026)

Auftrag von Christian (23.11.): Detailrunde auf dem Brückenkopf.
- Türen, die man öffnen und schliessen kann.
- Spieler und KI haben die nötigen Bewegungen, zum Beispiel durch ein Fenster in ein Haus klettern.

## Türen

- **Bestand:**
  - Alle 990 begehbaren Häuser (15 von Hand, 975 automatisch) haben an der Türöffnung eine Doppelflügeltür (Actor `ASakuraDoor`, Ordner `Objekte/Tueren`).
  - Etwa jede vierte Tür steht beim Start offen (fest an die Hausnummer gebunden).
- **Modell `SM_Tuer_Fluegel`** (`351_blender_tuer.py`, 2472 Dreiecke):
  - Gestemmte Holztür mit Friesen, zwei Füllungen unten und Glasfeld mit Kreuzsprosse oben.
  - Langschild mit Klinke beidseitig, drei Bänder.
  - Ein Flügel ist 70 cm breit. UE skaliert ihn auf die Öffnung (1,4 m breit, Höhe min(2,25 m, Geschosshöhe − 0,3 m)).
  - Materialien `M_TU_*` mit wenig Eigenleuchten, damit die Innenseite nicht schwarz wird.
- **Verhalten:**
  - Die Flügel sitzen innen bündig in der Wand und schwingen in 0,55 s nach innen auf.
  - Geräusche `S_Tuer_Auf` (Klinke und Knarren) und `S_Tuer_Zu` (Schlag und Falle), selbst erzeugt mit `352_tuer_ton.py`.
- **Kollision:**
  - Geschlossen hält die Tür Figuren auf.
  - Sobald sie aufgeht, gehen Figuren durch.
  - Kugeln und Sicht hält das Türblatt immer auf.
  - Das Navmesh sieht die Türen nicht, die KI plant also durch geschlossene Türen.
- **Spieler:** F öffnet bzw. schliesst die Tür vor einem (Reichweite 2,2 m, man muss hinschauen). F hat Vorrang: im Fahrzeug Aussteigen, sonst Tür, sonst Einsteigen, sonst «Folgen». HUD: «F: TÜR ÖFFNEN / SCHLIESSEN». iPad: Knopf TÜR AUF / TÜR ZU erscheint nur vor einer Tür.
- **KI:** Kommt eine KI-Figur in den Auslöser (2,2 m vor und hinter der Tür), öffnet sie die Tür und lässt sie offen.
- **Setzen:** `353_tueren_setzen.py` (Commandlet). Liest `derived/haeuser_begehbar_{bruecke,karte}.json`, löscht alte Türen und setzt alle neu.
  - Position: x = tür.x·100, y = −tür.y·100, z = (zb − 500)·100.
  - Drehung aus `tuer_rein`.
  - Importiert auch Mesh, Materialien und Geräusche.

## Klettern

- **Spieler:** Leertaste (iPad: Knopf KLETTERN, erscheint nur, wenn etwas zum Klettern da ist). HUD: «LEERTASTE: KLETTERN» bzw. «LEERTASTE: DURCHS FENSTER».
- **Was geht:**
  - durch Fenster (Erdgeschoss, Brüstung 0,9 m über dem Boden),
  - über Mauern, Zäune und Brüstungen,
  - auf Kanten von 38 cm bis 1,95 m Höhe.
  - Die Öffnung über der Kante muss mindestens 95 cm hoch sein, der Landeplatz für eine kniende Figur frei und höchstens 4 m tiefer.
  - Über Türen wird nicht geklettert.
- **Ablauf (`ASakuraCharacter::FindVault`/`StartVault`):**
  - Erkennung: 20 waagrechte Fühler von 25 cm bis 2,6 m finden Kante und Sturz. Ein Strahl von oben misst die Kante genau. Dann wird ein Landeplatz 30–180 cm dahinter gesucht, Durchgang und Landeplatz werden mit der knienden Kapsel geprüft.
  - Bewegung: Die Figur geht in die Knie und folgt dem Weg Start → über die Kante → dahinter → Landung (zusammen etwa 0,6–1,4 s, Sprung-Pose aus dem Mannequin-Set). Danach steht sie wieder auf, wenn Platz ist.
  - Netzwerk: Der Server rechnet, der Weg wird repliziert (`FSakuraVaultPath`). Der eigene Client spielt ihn mit.
- **KI:** Will eine KI-Figur laufen und kommt 1 s nicht vom Fleck, versucht sie zu klettern, Richtung Ziel oder geradeaus. Danach 2 s Pause.

## Getestet (im Spiel, Mission `bk_test_haus`, Haus an der Hauptstrasse West)

- Offene Tür: Die Figur läuft 12 m ins Haus.
- Tür mit F geschlossen: Die Figur bleibt direkt vor dem Türblatt stehen.
- Fenster: «Rabe durchs Fenster, Kante 110 cm, Landung 92 cm tiefer». Die Figur steht danach 1,5 m im Haus und wieder aufrecht.
- KI (`bk_test_ki_haus`): Brand öffnet die geschlossene Tür selbst, beide gehen hinein und halten im Haus.
- Fotos: `Saved/Fotos/tueren_bogen1.jpg`.
- Nicht geprüft:
  - Klettern der KI, wenn sie hängt (gleiche Funktion wie beim Spieler, nur der Auslöser ist neu).
  - Touch-Knöpfe auf dem iPad.
  - Mehrspieler.

## Grenzen / offen

- Fenster im Obergeschoss sind von aussen nicht erreichbar (zu hoch, wie gewollt). Von innen kann man hinausklettern, landet aber nur, wenn der Boden höchstens 4 m tiefer ist.
- Keine eigene Kletter-Animation, nur die Sprung-Pose.
- Die KI klettert nicht gezielt durch Fenster (keine Navmesh-Links), nur wenn sie festhängt.
- Türen der Scheunen, Garagen und der ARA sind weiterhin nur aufgemalt.

## Testoptionen

- `?FotoTuer=<s>`: nach s Sekunden die Tür vor der Figur bedienen.
- `?FotoKlettern=<s>`: nach s Sekunden klettern (Lage vorher und 2 s danach im Log).

Sicherung vor dem Umbau: `_sicherung/Source_2026-11-23_vor_Tueren`.
