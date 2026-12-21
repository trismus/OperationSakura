# Blackhawk: freie Sicht für die Schützen im Laderaum (Stand 03.12.2026, 19:00)

Meldung von Christian (03.12., 18:24): Als Schütze im Helikopter nehmen einem viele Objekte im Helikopter die Sicht.

## Befund (Fotos aus der Ego-Sicht, Türen offen)
- Türschützen (Sitze 2 und 3, Crew-Fenster): Sicht war schon frei. Nichts geändert.
- Laderaum (Sitze 4–9): Sicht stark verdeckt.
  - Die Plätze lagen 55 cm neben der Mitte, also tief im Rumpf. Im Bild standen Türholm, Minigun-Lafette und der Türschütze.
  - Das Modell hat in jeder Schiebetür ein 12,7-mm-MG mit Lafette. Das Spiel nutzt diese MG nicht.
  - Über der Tür hängt eine Abseil-Stange mit Seilen, rechts aussen die Rettungswinde (grosser Kasten mit Haken im Bild).
- Seit dem Befehl Aufsitzen besetzen die Kameraden die Tür-MG. Der Spieler sitzt darum oft im Laderaum.

## Änderung
1. **Sitzplätze an die Türkante** (`ASakuraVehicle::SeatLocal`, Blackhawk, Sitze 4–9): y ±108 cm statt ±55 cm. Höhe und Reihen bleiben (x 370 / 310 / 250, Auge 1,65 m).
2. **Modell bereinigt** (`622_blender_blackhawk_tueren.py`, Liste `WEG_MAT`): entfernt sind die 12,7-mm-MG (`50Gun`), ihre Lafetten (`50Mount`), Abseil-Stange und Seile (`Rope`, `Rope-pole`, `Rope-clamp`) und die Rettungswinde (`Hawk_Winch`). Die Ladung (`EquipmentCase`) war schon weg. Die Miniguns an den Crew-Fenstern bleiben.
3. Import nur für den Blackhawk: `625_blackhawk_import.py` (aus 624, ohne Piranha). Ablauf in `heli_sicht_modell.sh`.

Sicherung des alten Rumpfs: `export/assets/fahrzeuge/_sicherung_SM_Blackhawk_Rumpf_vor_freie_sicht.fbx`. Code-Sicherung: `_sicherung/Source_2026-12-03_vor_Aufsitzen/`.

## Test (Mac, `test_heli_sicht.sh`, Mission `bk_test_heli_sicht`)
- Aufruf: `test_heli_sicht.sh [bauen|-] [Präfix] ["Name:SitzNr:Blick ..."]`. Fotos `Saved/Fotos/hs_*.png`.
- Sitz 4 (links) und Sitz 5 (rechts), Blick quer hinaus und 45° nach unten: frei. Die Winde ist nicht mehr im Bild.
- Sitz 7, Blick schräg nach hinten: rechts im Bild die zurückgeschobene Tür. Sitz 9, Blick schräg nach vorn: links im Bild Türholm und Kamerad.
- **Hinweis:** Die Fotos nach dem Modell-Umbau konnte Claude nicht ansehen (Datei-Übertragung vom Mac gesperrt, Anmeldung abgelaufen). Geprüft sind sie nur grob über die Pixelverteilung. Die Fotos vor dem Modell-Umbau (nur Sitzplätze verschoben) hat Claude angesehen.

## Offen
- Eagle und Piranha: Sicht der Mitfahrer nicht geprüft (Christian testet).
- Im Flug nicht geprüft.
- Der Rumpf ist an den Türen nun ohne 12,7-mm-MG. Wer sie als Schmuck zurück will: Namen aus `WEG_MAT` streichen und `heli_sicht_modell.sh` laufen lassen.
