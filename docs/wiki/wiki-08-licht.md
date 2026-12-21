# Wiki 08 – Licht: neutrales Tageslicht (19.11.2026)

Vorgabe Christian: kein Testlicht mehr, die Welt soll möglichst realistisch aussehen.

## Stand (Level `Geisshöfe`, gespeichert)
| Actor | Einstellung |
|---|---|
| Sonne (`DirectionalLight`) | Farbe weiss, Temperatur 5800 K, Intensität 10, Pitch −50°, Yaw −158° |
| Himmelslicht (`SkyLight`) | Intensität 1,0, Real Time Capture |
| Nebel (`ExponentialHeightFog`) | Dichte 0,002, Inscattering schwarz (Farbe kommt aus der Atmosphäre) |
| `Schwaden_6`, `Schwaden_7` (LocalFogVolume) | Albedo neutral (0,90 / 0,92 / 0,95) |
| GameMode | World Settings → `GM_SakuraDemo` (Blueprint-Kind von `SakuraGameMode`, `TestSkyLightBoost = 1`) |

Skript: `Gelaende/scripts/161_tageslicht.py`. Auslesen: `160_licht_info.py`.

## Ursachen des Blaustichs
1. **Die Sonne war blau.** `94_abend.py` setzte `unreal.Color(255,140,70,255)` und meinte Orange. `unreal.Color` nimmt die Werte aber in der Reihenfolge **b, g, r, a**, daraus wurde r 66 / g 138 / b 255. Merksatz: Lichtfarben mit `set_light_color(unreal.LinearColor(r,g,b,1))` setzen.
2. **Testlicht im GameMode:** `TestSkyLightBoost = 4` vervierfachte das (blaue) Himmelslicht zur Laufzeit.
3. Nebel und Schwaden waren noch auf Abendstimmung (warm) eingestellt.

## Offen
- `TestSkyLightBoost` steht im C++ weiter auf 4 (Standardwert in `SakuraGameMode.h`). Sauber ist: dort auf 1 setzen oder den Block entfernen, dann kann die GameMode-Überschreibung im Level wieder weg.
- Im Play wirkt der Boden hell und etwas ausgewaschen. Belichtung (Auto Exposure) und Bodenmaterial `M_GeisshofVorschau` prüfen.
- Sonnenrichtung ist geschätzt, die Nordrichtung der Karte ist nicht nachgerechnet. Für «14 Uhr» Azimut aus den LV95-Achsen ableiten.
- Hauswände im Schatten sind sehr flach (keine indirekte Beleuchtung, Mobile Forward ohne Lumen).
- Abendstimmung (wiki-04, «wärmer, weniger violett») bei Bedarf als zweite Variante neu aufbauen, mit richtiger Farbreihenfolge.
