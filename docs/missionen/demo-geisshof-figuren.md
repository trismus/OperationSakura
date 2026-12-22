# Demo «Geisshof»: Spielfiguren mit Skelett und Animation (17.11.2026)

Entscheid Christian: **Weg C, Unreal-Mannequin** als Figur (statt Zylinder), mit Epics fertigen Animationen. Die Concept-Figuren (Gruppe Falke, Die Moorkrähen) kommen später auf dasselbe Skelett.

## Stand
Alle zwölf Figuren laufen als Mannequin im Spiel: Stehen in Gewehr-Haltung, Laufen (vor/zurück/seitwärts), Todes-Animation. Im Test gesehen: Rabe in der Aussenansicht, ein Kamerad mit Lauf-Animation. Log: 12× `SAKURA FIGUR … Idle 1 Lauf 1 Tod 1`.

## Inhalt
- Quelle: `UE_5.8\Templates\TemplateResources\High\Characters\Content\Mannequins` (128 Dateien, 126 MB), kopiert nach `Sakura\Content\Characters\Mannequins` → Pfad im Spiel `/Game/Characters/Mannequins/…`.
- Meshes: `SKM_Manny_Simple` (Männer), `SKM_Quinn_Simple` (Frauen: Nadel, Geist, Bonbon, Frei – nach den Concept-Tafeln).
- Animationen: `Anims/Rifle/MF_Rifle_Idle_ADS`, `Anims/Rifle/Jog/MF_Rifle_Jog_{Fwd,Bwd,Left,Right}`, `Anims/Death/MM_Death_Front_01`. Im Paket liegen ausserdem Walk, Pistol, HitReact, Reload, Fire, Jump (noch ungenutzt).

## Umsetzung (`ASakuraCharacter`)
- `SetupFigure()`: lädt Mesh und Animationen per `LoadObject`, setzt je Figur die Erkennungsfarbe über den Materialparameter **`Paint Tint`** (Moorkrähen bunt: Rabe violett, Nadel grün, Kessel orange, Geist graugrün, Bonbon pink, Funke rot-orange; Falke einheitlich oliv).
- Animation ohne Animation Blueprint: `AnimationSingleNode`, `UpdateAnimation()` wählt pro Tick nach Geschwindigkeit und Richtung, `PlayAnim()` wechselt nur bei Änderung. **Kein Überblenden** – Wechsel sind hart.
- `GetFigureName()`: Rufname aus Team und Rolle (Rabe, Nadel, Kessel, Geist, Bonbon, Funke / Brand, Hug, Moser, Keller, Frei, Lang). Steht im HUD.
- Fehlt das Mesh, bleiben die Zylinder sichtbar (Rückfall).
- Gefundener Fehler: `UpdateBodyVisibility` versteckte **alle** Figuren, weil `IsLocallyControlled()` auf dem Server auch für KI wahr ist. Jetzt: nur verstecken, wenn `IsPlayerControlled() && IsLocallyControlled()`.

## Neue Tasten
- **V**: Ego-Perspektive ↔ Aussenansicht (Kamera 3,8 m hinter, 1,5 m über der Figur).
- **Pfeiltasten**: drehen und nach oben/unten schauen (zusätzlich zur Maus).

## Offen
- Kein Waffenmodell in den Händen (Haltung ist da, Gewehr fehlt).
- Keine Überblendung, kein Zielen nach oben/unten am Körper, keine Treffer-/Schuss-Animation. Dafür braucht es ein Animation Blueprint (oder das mitgelieferte `ABP_Unarmed` als Vorlage).
- Farben wirken im Test bläulich (Testlicht, Himmelslicht ×4).
- Echte Figuren nach den Tafeln: Modelle auf das Mannequin-Skelett (`SK_Mannequin`) riggen, dann nur das Mesh in `SetupFigure()` tauschen.
- iPad: Mannequin-Meshes und 12 animierte Figuren nicht gemessen.
