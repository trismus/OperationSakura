# Figuren v5: KI-Gesichter, Ragdoll, Bodenkontakt, lose Teile (25.11.2026)

Baut auf `figuren-v4-geschlossen-und-bewegung` auf. Ziel war, die Figuren so natürlich wie möglich wirken zu lassen. Alle zwölf sind neu importiert, der Mac-Stand ist geprüft. Der iPad-Build ist gebaut, die Installation schlug fehl (`install 1`, iPad nicht erreichbar): `Gelaende/scripts/ipad_build.sh` nochmals laufen lassen, wenn das iPad angeschlossen und entsperrt ist.

## Gesichter mit KI restauriert

Skript `Charaktere/Skripte/v4_face.py` (Rechenumgebung, PyTorch auf CPU, Lader `spandrel`):

1. Kopf von vorn unbeleuchtet rendern (1024², 0,04 cm je Bildpunkt).
2. Gesicht finden (RetinaFace aus `facexlib`) und auf die 512er-Vorlage der Gesichtsmodelle ausrichten.
3. Mit **CodeFormer** restaurieren (Treue 0,7; bei Kessel und Moser 0,8).
4. Zurück in den Atlas: nur Texel des Kopfs, die von vorn sichtbar sind, gewichtet nach Blickwinkel.

Damit die Schärfe ankommt, bildet `v4_pipe.py` den Kopf im UV-Atlas mit 2,3-facher Kantenlänge ab.

- Automatisch gefunden: Rabe, Nadel, Bonbon, Funke, Brand, Hug, Keller, Frei, Lang.
- Von Hand gesetzte Augen-, Nasen- und Mundpunkte (Umgebungsvariable `LM`): Kessel (Gesichtsbemalung), Moser (Sonnenbrille).
- Ausgelassen: Geist (trägt eine Maske).
- Maske «voll» (ganzer Ausschnitt samt Haar) bei den Rebellen ohne Kopfbedeckung, sonst «oval» (nur Gesicht).

Versucht und verworfen: Real-ESRGAN auf den Körper. Die Quelle ist zu weich, der Gewinn war kaum sichtbar.

## Körperphysik

- **Ragdoll beim Fallen:** 0,22 s nach dem Tod übernimmt die Physik (`StartRagdoll`), mit Schwung aus der Laufbewegung und einem Stoss in Schussrichtung. Physik-Körper: `PA_Mannequin`, passt, weil die Figuren das Mannequin-Skelett teilen. Im Fahrzeug kein Ragdoll.
- **Füsse am Gelände:** zwei Bodenabfragen je Figur (nur stehend, sichtbar). Das Becken senkt sich, der höhere Fuss wird per Zwei-Bone-IK angehoben.
- **Kopf:** Kameraden schauen den Spieler zeitweise an, wenn er nah vor ihnen steht, sonst sehen sie sich um (Hals 40 %, Kopf 60 %). Nur mit gesenkter Waffe.
- **Trägheit:** beim Anlaufen lehnt sich der Körper vor, beim Bremsen zurück.

## Lose Teile

- `v4_rig.py` schreibt eine Maske als Vertexfarbe: dünne Teile (Fransen, Haarsträhnen, Antennen) und Stoff weit von der Beinachse (Mantel, Schösse). Hände und Füsse sind ausgenommen.
- `M_SakuraFigur` verschiebt diese Punkte (World Position Offset): Wind plus Parameter `Schwung`.
- `Schwung` kommt je Bild aus dem Spiel: eine gedämpfte Feder (rund 1,2 Hz), die der Bewegung nachhinkt und ausschwingt.

## Geprüft

- Figurenschau: stehen, laufen, fallen. Die Körper liegen nach dem Fallen dem Gelände entsprechend.
- Gefecht `gh_test_kontakt`, 30 s, 23 Treffer, kein Absturz.
- Nicht geprüft: iPad (Bildrate mit Ragdoll und Bodenabfragen), Mehrspieler (Ragdoll läuft je Gerät für sich, die Lage der Gefallenen kann abweichen).

## Stolpersteine

- Im Material heisst der Eingang von `Sine` in Python `''`, nicht `'Input'`. Sonst: «Missing Sine input», das Spiel zeigt das graue Standardmaterial.
- `basicsr` und `gfpgan` lassen sich nicht installieren. `spandrel` mit `spandrel_extra_arches` lädt die Gewichte direkt.

## Sicherung

`_sicherung/Source_2026-11-25_vor_Physik`. Hilfsskripte der Durchläufe liegen in `Gelaende/scripts/werkzeug/`.

## Was zu GTA-Niveau fehlt

- **Bewegungsdaten:** Motion Matching mit Epics kostenlosem «Game Animation Sample» (über 500 Mocap-Clips, Anlaufen, Stoppen, Wenden). Download über Fab im Epic-Launcher, mehrere GB.
- **Echte Körper und Gesichter:** MetaHuman (Mimik, Augen, Finger). Die gezeichneten Figuren müssten als Kleidung neu aufgebaut werden, und für das iPad Air 5 ist es schwer.
- **Scharfe Körpertexturen:** nur mit den Meshy-Originalen vom Windows-PC oder neu erzeugten Modellen.
- **Finger, Mimik, Stoff-Simulation:** brauchen Bones bzw. Stoffdaten, die diese Modelle nicht haben.
