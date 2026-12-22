# Anschlag und Zielfernrohr (Stand 20.11.2026)

Wunsch von Christian (20.11.): ein Zielfernrohr. Gebaut ist der **Anschlag** für alle Figuren und darauf das **Zielfernrohr** für den Scharfschützen. Passt zum Mockup HUD B («Anschlag als Schalter, Bildrand dunkelt ab, Visier erscheint, Bewegung wird langsamer»).

## Bedienung

| Eingabe | Wirkung |
|---|---|
| Rechte Maustaste halten | im Anschlag, solange gehalten |
| Taste **E** | Anschlag ein/aus (Schalter, wie der Touch-Knopf im Mockup) |

Das Zielfernrohr hat nur der **Scharfschütze** (Geist, Platz 4). Zum Ausprobieren mit Tab zu ihm wechseln.

## Was passiert

| | Ohne Anschlag | Anschlag (alle ausser Scharfschütze) | Zielfernrohr (Scharfschütze) |
|---|---|---|---|
| Bild | 90° | 62° (ca. 1,5-fach) | 6-fach (ca. 19°) |
| Anzeige | Fadenkreuz | Ring mit vier Strichen, roter Punkt, Bildrand dunkelt ab | schwarze Maske mit rundem Bild, Absehen, HUD ausgeblendet |
| Streuung | normal | × 0,55 | × 0,5 |
| Tempo | normal | halb | halb |
| Sprint | möglich | nein | nein |

- Der Wechsel dauert 0,22 s. Beim Zielfernrohr erscheint die Maske erst in der zweiten Hälfte der Bewegung.
- Die Maus wird im engen Bildausschnitt entsprechend feiner.
- Im Anschlag schaut man immer durch die Augen der Figur, auch wenn die Aussenansicht (V) aktiv ist.
- Beim Wechsel der Figur (Tab) und beim Tod löst sich der Anschlag.
- **Neu und spürbar:** Der Scharfschütze trifft *ohne* Blick durchs Zielfernrohr schlecht (Streuung × 12, das sind rund 1,8° statt 0,15°). Vorher war sein Gewehr auch aus der Hüfte punktgenau.
- Haltung zählt weiter: kniend × 0,6, liegend × 0,35, in Bewegung × 1,8.

### Absehen
Feines Kreuz in der Mitte, dicke Balken links, rechts und unten, oben nur der feine Strich. Punkte alle **5 Strich** (1 Strich = 1 m auf 1000 m), aus dem Bildwinkel gerechnet. Eine stehende Figur (ca. 1,8 m) ist auf 360 m gleich hoch wie der Abstand zweier Punkte.

## Getestet (Play im Editor)

- Taste E als Teamleiter: Ring-Visier, Zustandszeile «STEHT · IM ANSCHLAG», Bild enger.
- Tab zum Scharfschützen, E: Zielfernrohr mit Maske, Absehen und Punkten, HUD weg.

Nicht geprüft: rechte Maustaste halten (lässt sich über die Fernsteuerung nicht halten), Treffgenauigkeit und Tempo im Anschlag, Schiessen durchs Zielfernrohr, Mehrspieler, iPad.

## Noch nicht drin

- Kein Schwanken, kein Atemhalten, kein Rückstoss im Bild.
- Keine Ballistik (Geschoss fällt nicht), also auch kein Verstellen der Entfernung.
- Die KI nutzt den Anschlag nicht; ihre Genauigkeit ist unverändert.
- Keine Figur-Animation für den Anschlag (Aussenansicht und Mitspieler sehen keinen Unterschied).
- Kein Fernglas für den Teamleiter.
- Feuerknopf «nur im Anschlag» aus dem Mockup ist nicht umgesetzt: schiessen geht weiterhin auch ohne Anschlag.

## Technik

- `SakuraCharacter`: `bAiming` (repliziert), `SetAim`, `Server_SetAim`, `AimPressed/Released/Toggle`, `UpdateAimView` (Bildwinkel), `Turn`/`LookUp` (Mausfeinheit), `HasScope()`, `GetAimAlpha()`. Werte unter «Sakura|Anschlag»: `AimFOV 62`, `ScopeZoom 6`, `AimTime 0.22`, `SpreadAim 0.55`, `SpreadScope 0.5`, `SpreadScopeRifleFromHip 12`, `AimSpeedFactor 0.5`.
- `SakuraHUD`: `DrawAimSight`, `DrawScope`, `DrawRing`. Maske und Randabdunklung sind zwei 512er-Texturen, die beim ersten Gebrauch im Code erzeugt werden (`MakeRadialTexture`), keine Assets.
- `SSakuraHud` blendet sich im Zielfernrohr aus.
- `DefaultInput.ini`: `Aim = RightMouseButton`, `AimToggle = E`.
- Sicherung vor dem Umbau: `_sicherung/Source_2026-11-20_vor_Zielfernrohr`.
