# Operation Sakura – Squad-Charaktere in Blender (v0.2, 17.11.2026)

Alle zwölf Charaktere (siehe `squad-charaktere` und `squad-charaktere-bildreferenz`) als 3D-Figuren in Blender 5.3. Stand: Blockout vorhanden, Entscheid für KI-3D-Generator für die schönere Version.

## Zielbild und Entscheid (17.11.2026)
- Christian hat zwei detaillierte Concept-Tafeln geliefert («so hätte ich die gerne»): **Die Moorkrähen** (Rebellen: Nadel, Kessel, Rabe, Geist, Bonbon, Funke) und **Gruppe Falke** (Regierung: Brand, Hug, Moser, Keller, Frei, Lang). Detailgrad: Stofffalten, Tattoos, Flicken, Dreck, Ausrüstung.
- Auf den Tafeln ist **Rabe ein Mann, Geist eine Frau, Funke ein Mann**. Passt zu «frei wählbar», die Zuordnung ist nicht festgelegt.
- Der Blockout aus einfachen Formen (siehe unten) reicht für dieses Niveau nicht. **Entscheid: KI-3D-Generator** (Bild → texturiertes 3D-Modell), danach aufräumen für Unreal/iPad.
- **Figurenbilder aus den Tafeln:** zwölf ausgeschnittene PNGs (1024 × 1024) unter `C:\Users\admin\Documents\OperationSakura\Charaktere\referenz\` (`R1_Nadel` bis `R6_Funke`, `G1_Brand` bis `G6_Lang`). An einzelnen Rändern hängen noch kleine Reste der Nachbarfiguren.
- **Blocker:** Im Blender-MCP-Panel sind alle Generatoren (Meshy, Tripo, Hunyuan3D, Hyper3D) ausgeschaltet. Meshy meldet: einschalten im Panel «MCP for Blender» (Seitenleiste, Taste N) unter «AI Model Generation», Modell wählen, API-Key eintragen (kostenpflichtiger Plan nötig). Meshy kann A-Pose und echte Grösse, passt gut zum späteren Rigging.
- **Plan danach:** zuerst Rabe als Test, dann die anderen elf. Pro Figur: Modell importieren, Grösse und Ausrichtung angleichen, Polygonzahl senken (Retopologie), Texturen backen, Skelett (UE5-Mannequin) und Import nach Unreal.

## Dateien
- **`C:\Users\admin\Documents\OperationSakura\Charaktere\squad_charaktere.blend`**: der Blockout (v1), zwölf Collections `R1_Rabe` bis `R6_Funke` und `G1_Brand` bis `G6_Lang`, dazu drei Text-Blöcke mit dem Bau-Skript. Eigene Datei, `geisshof_vorschau.blend` wurde nicht angefasst.
- In der offenen Geisshof-Datei liegt zusätzlich eine neue Szene `Squad_Charaktere` mit der verfeinerten Version (v2) und der Aufstellung. Sie ist **nicht gespeichert**. v2 hat Gesichter, Finger, Stiefel mit Schnürung, Haarsträhnen, abgerundete Kanten und Schmutz, wirkt aber weiterhin wie ein Blockout.

## Blockout-Aufbau
- Meter, Figuren ca. 1,8 m, Blick nach -Y, A-Pose.
- Gemeinsame geschlechtsneutrale Basisfigur, darauf einzelne Teile als eigene Objekte (Kleidung, Haare, Helm, Rucksack, Waffe usw.), alle an einem Empty `<Name>_root`.
- Low-Poly, je Figur 57 bis 153 Objekte aus einfachen Formen. Tarnmuster der Regierung als prozedurales Material.

## Noch offen
- Rigging (UE5-Mannequin), Meshes zusammenführen, Texturen backen.
- Welcher Generator (Meshy/Tripo/Hunyuan3D/Hyper3D) und wie viel Budget für zwölf Modelle.
- Waffen: Gewehrmodelle sind Platzhalter, reale Typen offen. Generierte Figuren tragen ihre Waffe fest im Modell, ein Tausch wäre dann nicht möglich (Entscheidung: Waffe getrennt modellieren oder fest lassen).
