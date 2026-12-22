# Operation Sakura – Charakter-Factsheets (v1, 17.11.2026)

Zwölf Factsheets (Die Moorkrähen und Gruppe Falke) als Design-Canvas im Layout der KI-Referenzsheets (Variante C von Kessel/Nadel): Profil, vier Ansichten, Silhouette und Mass, Farbpalette, Look, Ausrüstung, KI-Profil und Funkstil, Produktionsstatus. Die Canvas liegt in Claude (Artefakt «Operation Sakura – Charakter-Factsheets (12 Figuren)»). Die Daten stammen aus `squad-charaktere` und `squad-charaktere-bildreferenz`, die Ansichten aus den Concept-Tafeln (siehe `squad-charaktere-factory`).

## Entscheide und Annahmen (bitte bestätigen)
- **Geschlecht nach den Tafeln:** Rabe Mann, Nadel Frau, Kessel Mann, Geist Frau (Biologin), Bonbon Frau, Funke Mann (wie im Charakterdoc «er»). Regierung: Brand, Hug, Moser, Keller, Lang Männer, Frei Frau.
- **Grössen:** Aus den Render-Sheets übernommen: Nadel 1,72 m, Bonbon 1,72 m, Kessel 1,90 m. Alle anderen sind **Vorschläge**: Rabe 1,84, Geist 1,68, Funke 1,78, Brand 1,82, Hug 1,76, Moser 1,85, Keller 1,80, Frei 1,70, Lang 1,80 m. Auf den Sheets als «Vorschlag» markiert.
- **Kennfarben (aus den Namenspinseln der Rebellen-Tafel gemessen):** Rabe Violett `#6C36A0`, Nadel Grün `#79961C`, Kessel Orange `#F27908`, Geist Grau `#777478`, Bonbon Pink `#ED49A5`, Funke Rot `#B21E1F`. Regierung einheitlich Oliv `#5C6B3A`.
- **Waffen und Rucksack als separate Module** (die Render-Sheets zeigen sie auch separat). Entscheid zu «fest oder getrennt» bleibt offen.
- **Farbpalette** ist aus den Tafel-Ausschnitten gemessen (Oberkörper, Hose, Stiefel, Akzente), nicht aus den Render-Sheets. Die Basisfarben sind in den Tafeln bewusst gedeckt, die Identität steckt in den Akzenten.

## Gemeinsame Ideen für alle Sheets
- Pink wird bei Nadel, Kessel und Bonbon zur Gruppenfarbe (Anarchie-A, Spray). Entweder bewusst als Moorkrähen-Zeichen festlegen oder pro Figur auf eine Leitfarbe reduzieren, sonst verwechselt man Bonbon und Nadel aus Distanz.
- Gesichtsbemalung Kessel ist auf den Render-Sheets blau (Doc: gelb-orange).
- Rotes und weisses Kreuz (Bonbon, Frei) sind geschützte Zeichen, vor einer Veröffentlichung prüfen.
- Technikangaben der Render-Sheets (UE5.7, 56–72k Dreiecke, 4K) sind Illustration. Projekt: UE 5.8, Ziel für iPad Air 5 eher LOD0 15–25k und 1K–2K-Texturen.

## Prompt-Vorlage für neutrale Turnarounds (Bildgenerator)
Ziel: A-Pose, Kopf geradeaus, keine Perspektive, vier Ansichten, als Eingabe für den 3D-Generator.

> Character reference sheet, orthographic turnaround of ONE character, four full-body views in a row: front, left side, back, right side. Neutral A-pose, arms slightly away from the body, head level looking straight ahead (no head tilt, no looking up), no perspective distortion, same scale, feet on one common ground line, even soft studio light, plain dark grey background, no text. Realistic gritty game-character style, worn and dirty materials. No weapon in the hands. Character: {NAME}, {ROLE}, {GENDER}, {AGE} years old, {HEIGHT}, {BUILD}. Outfit: {OUTFIT}. Gear shown on the body: {GEAR}. Colour accent: {ACCENT}.

| Figur | Fill-in |
|---|---|
| Rabe | man, 34, 1.84 m, lean. Long tattered black coat with purple lining and a raven emblem on the back, camo shirt, dark scarf, long dark hair. Gear: radio on shoulder, binoculars on chest, map tablet, belt pouches. Accent: violet |
| Nadel | woman, 22, 1.72 m, slim athletic. Green mohawk with shaved sides, studded black vest with patches and a skull on the back, purple wristband, patchwork trousers (tartan, leopard), tattoos. Gear: small backpack, belt pouches. Accent: green |
| Kessel | man, 31, 1.90 m, tall, broad, heavy. Bright patchwork vest, ammo belt across the chest, gas mask on hip belt, goggles on headband, blue face paint, beard, hair bun, tattoos. Gear: large backpack with rolled mat. Accent: orange and blue |
| Geist | woman, 26, 1.68 m, slim. Pale face with dark eye rings, hood, dark scarf, ragged ghillie cape of frayed dark olive strips. Gear: binoculars. Accent: grey, olive |
| Bonbon | woman, 27, 1.72 m, medium. Pink hair in a bun, scarf, hand-sewn red-cross armband with a small skull, light bib trousers with pink splashes. Gear: medic backpack with red cross, scissors in pockets, plush bunny on belt. Accent: pink |
| Funke | man, 25, 1.78 m, wiry. Short red hair, welding goggles on forehead, rust-orange coverall with burn holes, rainbow wire bracelet. Gear: tool belt with pliers, grenades and coloured bottles on belt, backpack with cable coil. Accent: orange, red |
| Brand | man, 38, 1.82 m. Dark green-brown digital camo uniform, helmet with netting and headset, plate carrier with pouches, officer rank bars on shoulder tabs. Gear: radio with antenna, binoculars, map in chest pocket. Accent: none (uniform) |
| Hug | man, 20, 1.76 m, slim. Same uniform, helmet slightly too large with netting, standard vest, clean. Accent: none |
| Moser | man, 33, 1.85 m, sturdy, beard. Bleached camo uniform, helmet with goggles. Gear: ammo belts across the chest. Accent: brass ammo |
| Keller | man, 30, 1.80 m. Clean uniform, ghillie hood and cape, camo scarf, gloves, little gear. Accent: none |
| Frei | woman, 28, 1.70 m. Uniform, helmet, green medic vest with white cross on chest and back. Gear: large medical bag. Accent: white cross |
| Lang | man, 29, 1.80 m. Uniform, helmet with goggles. Gear: large backpack with shovel, bolt cutters, rope, jerrycan on chest. Accent: red bolt cutters |

## Offen
- Die Annahmen oben bestätigen oder korrigieren (besonders die vorgeschlagenen Grössen).
- Look festlegen: gerendert (Variante C) oder Tuschezeichnung der Tafeln.
- Für Rabe, Geist, Funke und die sechs Falken gibt es noch keine KI-Render-Sheets.
