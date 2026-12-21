# Fahrzeuge: Piranha-Turm, Innensicht, Sitzplan, Heli-Türen; dazu RPG, Klänge, Strassenbreite (Stand 01.12.2026, 16:00)

Auftrag von Christian (01.12., 15:17), alles freigegeben:
1. Turm des Piranha spielbar (drehen, heben/senken, schiessen).
2. RPGs fliegen «in einer Banane». Wasser tönt wie Meeresrauschen. Schritte tönen wie Stöckelschuhe auf Eisen.
3. Alle Fahrzeuge: Innensicht, Sitzwechsel auch in der Fahrt, Anzeige der Sitzbelegung.
4. Heli: Türen öffnen, Pilotensicht durchs Cockpit, Passagiere mit Sicht nach draussen.
5. Strassen generell auf die Breite des Piranha.

Sicherung vor dem Umbau: `_sicherung/Source_2026-12-01_vor_Turm_Innensicht/`.

## Piranha-Turm
- Modell: `621_piranha_turm.py` trennt aus `meshy_piranha.blend` den Turm (Flächen über z 1,945 m im Bereich x −1,42…1,0) und das Rohr (x > 1,18, |y| < 0,2). Deckplatten schliessen Rumpfdach und Turmboden. Vorher `620_piranha_profil.py` (Profil messen).
  - `SM_PiranhaM_Turm` (8'500 Dreiecke, Ursprung = Drehpunkt −0,2 / 0 / 1,99 m), `SM_PiranhaM_Rohr` (760, Ursprung = Schildzapfen 1,15 / 0 / 2,22 m), `SM_PiranhaM_Karosserie` ohne Turm (50'800).
- Sitz 1 heisst jetzt **Turmschütze** (vorher Turmluke): sitzt geschützt im Turm, Auge 2,62 m (knapp über dem Turmdach).
- Der Turm folgt dem Blick des Schützen mit 70°/s, das Rohr mit 40°/s, Höhe −8° bis +45°. Die Wannenneigung wird ausgeglichen.
  - Spieler: Ziel ist der Punkt, auf den die Kamera schaut (auch aus der Aussenansicht). KI: ihr Ziel.
  - HUD: vier Winkel zeigen, wohin das Rohr gerade zeigt (gelb = noch nicht auf dem Ziel). Text «TURM RICHTET».
  - Geschossen wird aus der Mündung in Rohrrichtung. Feuer geht erst, wenn das Rohr bis auf 3° (KI 5°) auf dem Ziel liegt. Feuern ohne Anschlag erlaubt; Anschlag (RMT / ANSCHLAG) = Zieloptik 4×.
- Bordkanone `bk30` (`SakuraWeapons.cpp`): 30 mm, 200 Schuss/min, Gurt 160 (+2), 1050 m/s, Schaden 260, jede Patrone Leuchtspur, **Sprenggeschoss** (Splitterkreis 3,5 m, 90 Schaden; neue Felder `ImpactBlastRadius` / `ImpactBlastDamage`, `USakuraBallistics::ImpactBlast`). Klänge `S_W_Kanone_Schuss`, `S_W_Fern_Kanone`.
- Technik: `SakuraVehicleExtras.cpp` (`ApplyExtras`, `TickTurret`, `SetTurretAim`, `GetTurretMuzzle`, `IsTurretOnTarget`, `UpdateExtras`). Repliziert: `TurretYaw`, `GunPitch`. Client sendet `Server_TurretAim` (20 Hz). `ASakuraCharacter::GetFireAim` und `GetVisualMuzzle` nehmen für den Turmsitz die Mündung. Log alle 3 s: `SAKURA TURM: …`.
- Der Turm bekommt die Teamfarbe wie der Rumpf (`PaintMIDs`).

## Innensicht (Taste V bzw. Knopf SICHT)
- Die Meshy-Modelle haben keinen Innenraum. Darum: Sitzt der eigene Spieler verdeckt im Fahrzeug und schaut in der Ego-Sicht, wird das Aussenmodell **nur für ihn** ausgeblendet und ein Innenraum-Mesh gezeigt (`UpdateExtras`, `UsesInterior`).
  - **Eagle:** das frühere Eagle-Modell (`SM_Eagle_Karosserie`) mit Armaturenbrett, Frontscheibe, Wischern, Motorhaube.
  - **Piranha:** neuer Innenraum `SM_Piranha_Innen` (`623_piranha_innen.py`): Fahrer mit drei Winkelspiegeln, Armaturenbrett, Lenkrad; Kampfraum mit Bänken und je vier Sehschlitzen. Sitzhöhen angepasst (Fahrer Auge 1,68 m, Kampfraum 1,63 m).
  - **Blackhawk:** das Modell selbst. `M_BH_Basis` und `M_BH_Oliv` sind jetzt beidseitig, damit man innen Wände, Holme und Dach sieht. Pilot sitzt neu bei x 588, Auge 1,68 m: Instrumentenbrett, Knüppel und Nase im Blick.
- Im Anschlag (aus dem Fenster zielen) gilt die Ego-Sicht, also auch der Innenraum.
- Beim Einsteigen bleibt zuerst die Aussenansicht (wie bisher).

## Sitzplan und Sitzwechsel
- Neuer Sitzplan links oben (`SakuraSeatPlan.h`): Draufsicht, Front oben. Besetzt = gefüllt, eigener Platz = rosa, Plätze mit Schussfeld = gelber Rand, Kurzzeichen F (Fahrer), T (Turm), L (Luke), P / K (Pilot / Kopilot), MG. Unten «n / N BESETZT».
  - iPad: Die Plätze sind die Sitzknöpfe (Tipp = Platz wechseln). Mac ohne Touch-Fläche: gleiche Anzeige im HUD, Wechsel mit Strg+1…9 oder N.
- Sitzwechsel ging schon in der Fahrt. Neu: Gibt der Spieler das Steuer in der Fahrt ab (über 9 km/h), fährt der Kamerad bis 300 m geradeaus weiter statt anzuhalten (`HandOverWheel`). Danach gilt der Kartenbefehl.

## Helikopter-Türen
- `622_blender_blackhawk_tueren.py` (aus `390` abgeleitet, läuft mit `-b`): Schiebetüren als eigene Meshes `SM_Blackhawk_TuerL/R` (gleicher Ursprung wie der Rumpf). Die Kisten im Laderaum (`EquipmentCase`) sind entfernt, dort sitzen die Passagiere.
- Türen fahren 1,6 m nach hinten (ca. 1 s). Zustand `bDoorsOpen` repliziert, Klang `S_Tuer_Auf/Zu`.
  - Taste **O** bzw. Knopf **TÜREN AUF / TÜREN ZU** (jeder Insasse).
  - Ohne Spieler an Bord öffnet die Besatzung selbst, sobald jemand im Laderaum sitzt.
- Laderaum (Sitze 4–9) schiesst **nur bei offenen Türen** (`CanSeatFire`). HUD: «TÜREN ZU (O: ÖFFNEN)». Türschützen (Sitze 2, 3) schiessen immer.
- Laderaum-Sitze liegen neu in der Türöffnung (x 370 / 310 / 250, Auge 1,65 m).

## RPG-Flugbahn
- Ursache der «Banane»: Die Rakete verliess das Rohr mit 115 m/s und fiel sofort mit halber Schwerkraft. Das Visier hob den Schuss dafür an. Dann beschleunigte der Motor entlang der schon geneigten Bahn.
- Neu (`SakuraExplosive`): Solange der Motor brennt (1,3 s, ca. 330 m beim RPG-7), fliegt die Rakete gerade. Danach sinkt sie flach (0,25 g). `ZeroAngle` rechnet entsprechend (bis zur Brennweite kein Vorhalt nach oben). Gilt für RPG-7, Panzerfaust 3 und M72.

## Klänge (`610_audio_stiefel_fluss.py`, `611_audio_import_neu.py`)
- **Schritte:** Kampfstiefel. `S_Schritt_Gras_1–4` neu (weicher, tiefer Tritt, kein Klicken), `S_Schritt_Beton_1–4` neu (trocken, dumpf). Untergrund: Treffer auf etwas anderes als Landscape (Strassenband, Brücke, Hausboden) oder näher als 2,6 m an einer Strassenachse (`FSakuraRoadNet::IsRoadAt`) = Beton, sonst Wiese (`ASakuraCharacter::IsOnHardGround`).
- **Fluss:** `S_Amb_Fluss` neu: gleichmässiges, dunkles Fliessen mit kleinen Glucksern, **ohne** An- und Abschwellen (das klang wie Brandung). Lautstärke fast halbiert (`UpdateAmbience`).

## Strassenbreite
- `310_bk_strassen.py`, `BREITE` (m), alt → neu: 20/21: 7,0 → 8,0; 9: 6,0 → 7,0; 10: 4,2 → 5,6; 11: 3,2 → 4,4; 15: 2,2 → 3,6; 16 (Fussweg): 1,3 → 1,6. Massstab: Piranha 2,70 m breit. Sicherung `_sicherung_310_vor_breite.py`.
- `strassen_breit_daten.sh` (310 + 311 für bk, gh, rt) und `strassen_breit_import.sh` (312 je Level, im Reusstal danach `544`). Stand siehe `_log/strassen_breit.txt`, `_log/strassen_breit_import.txt`.
- Nicht angepasst: Fachwerkbrücke (Deck 4,8 m, reicht für den Piranha), Abstand der Bäume und Häuser zur Strasse.

## Testhilfen
- Foto-Optionen neu: `?FotoSitzNr=<n>`, `?FotoEgo=1`, `?FotoTueren=1`, `?FotoFeuer=<s>`.
- Achtung: `FotoBlick` ist absolut. Der Test-Heli in `bk_test_heli` steht mit Gier −75°.
- Fotos (Saved/Fotos): `t_turm1/2`, `v_turm_ego`, `t_pir_fahrer`, `t_pir_kampf`, `t_eagle_fahrer`, `v_heli_pilot`, `v_heli_lade`, `v_heli_lade_zu`, `v_heli_aussen`.

## Offen
- Turm: keine Koaxial-MG, kein Rückstoss am Rohr, kein Turmgeräusch (`S_Amb_Turm` ist erzeugt, aber nicht eingebaut). Der Schütze sieht aus der Optik das eigene Rohr nicht (liegt unter dem Turmdach).
- Radfahrzeuge bleiben unzerstörbar, auch gegen die Bordkanone.
- Piranha-Innenraum ist einfach (Kästen). Eagle-Innenraum ist 30 cm schmaler als das neue Aussenmodell.
- Mitfahrer und Besatzung sieht man von innen nicht (verdeckte Insassen sind unsichtbar).
- KI-Pilot nach Sitzwechsel in der Luft: nicht geprüft.
- Mehrspieler (Client) für Turm und Türen nur gebaut, nicht geprüft.
