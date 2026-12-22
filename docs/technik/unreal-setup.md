# Unreal-Setup für Operation Sakura (Entwurf v0.1, 17.11.2026)

Ableitung aus `demo-szenario-geisshof`, `konzept-operation-sakura` (Plattform, Server), `squad-design` und `gelaende-pipeline`. Alles hier ist ein **Entwurf bis zum iPad-Technik-Test**. Was nicht belegt ist, steht unter «Zu prüfen».

## 1. Grundentscheide
| Thema | Entwurf | Stand |
|---|---|---|
| Engine | UE 5.7 (aktuelle Version, 5.7.4 existiert) | Version auf Christians Rechner noch bestätigen |
| Renderer iPad | **Mobile Forward**, Metal. Mobile Deferred als Alternative testen (effizienter bei vielen dynamischen Lichtern) | Technik-Test |
| Lumen | **aus.** Lumen läuft laut Epic-Doku nicht auf iOS/iPadOS | belegt |
| Nanite | **aus** für den iPad-Build. Auf M1 vom Mac-Port als nicht unterstützt eingestuft, auf iOS Asserts gemeldet (UE 5.6.1) | belegt (Forum/Epic-Blog) |
| Beleuchtung | **Gebacken** (Static Lighting), eine Directional Light als Sonne, Stationary nur wo nötig | Entwurf |
| Schatten | Cascaded Shadow Maps, kurze Distanz, keine Virtual Shadow Maps | Entwurf |
| Anti-Aliasing | Mobile: MSAA oder SMAA (UE 5.7: `r.Mobile.AntiAliasing=5`) | SMAA belegt, Wahl im Test |
| Zielplattformen | iPadOS (Hauptziel), Windows (Entwicklung/Test), Linux Dedicated Server | Entwurf |
| Framerate-Ziel | 30 fps stabil als Mindestziel, 60 fps als Wunsch (PUBG Mobile als Massstab) | Vorschlag |

## 2. Engine-Build und Toolchain
- **Source-Build der Engine** (GitHub) einplanen: Dedicated-Server-Targets brauchen nach bisherigem Wissen eine Engine aus dem Quellcode, nicht die Launcher-Version. **Zu prüfen.**
- **iOS-Builds:** Mac mit Xcode nötig. Epic-Doku (Stand UE 5.6) nennt iOS 15+ als Ziel und Xcode 16.1 empfohlen; für 5.7 ist die Seite noch nicht aktualisiert.
- **Risiko iOS 26 SDK:** Apple verlangt seit 28.4.2026 das iOS-26-SDK; Forumsmeldungen zu UE 5.7.4 sprechen von weiterhin gebauten iOS-18.1-SDK und von Packaging-Fehlern mit Xcode 26.x. Für **TestFlight-Verteilung** muss das früh getestet werden.
- Linux-Server: Cross-Compile von Windows mit der Linux-Toolchain (Version zur Engine-Version passend), Betrieb als `systemd`-Dienst, UDP 7777.

## 3. Projekt-Einstellungen (erste Fassung)
**Rendering**
- Mobile Shading: Forward; Mobile HDR nach Test.
- Nanite aus, Lumen (GI und Reflexionen) aus, Virtual Shadow Maps aus, Mesh Distance Fields aus, Ray Tracing aus.
- Allow Static Lighting an.
- Skalierung per **Device Profile** für iPad Air 5 (View-Distanz, Schattenqualität, Textur-Pool, Auflösung). Fester Eintrag in `DeviceProfiles.ini`.

**Plattform iOS**
- Metal, minimale iOS-Version 15 oder höher (nach Test). Landscape only.
- Touch: virtuelle Joysticks vorerst als Platzhalter, Controller und Maus/Tastatur parallel.

**Input:** Enhanced Input, Aktionen als Daten (Bewegen, Zielen, Feuern, Karte öffnen, Teamwechsel, Befehl).

**Netzwerk:** serverautoritativ, Replikation ab Tag 1. Eine Map pro Szenario, Szenario wird per Datei geladen (siehe 6). Iris nicht nutzen, solange es experimentell ist (zu prüfen).

**Game:** C++-Projekt mit Blueprints für Feintuning. Ein Modul `OperationSakura`.

## 4. Plugins
| Zweck | Plugin / System | Bemerkung |
|---|---|---|
| Squad-KI | State Tree + AI Perception | Behavior Tree als Alternative, Entscheid im ersten KI-Test |
| Eingabe | Enhanced Input | |
| Spiellogik | Gameplay Tags | Befehle, Rollen, Zustände |
| UI/Taktikkarte | UMG, evtl. Common UI | Karte als Widget mit Render-Target der Höhenkarte |
| Vegetation | PCG (Procedural Content Generation) | Bäume aus `baeume.csv`-Ersatz, gebacken in Instanzen |
| Welt | World Partition **oder** manuelles Level-Streaming | im Technik-Test entscheiden |
| Wasser | Water-Plugin **oder** einfache Flächen | auf Mobile offen |
| Aus lassen | Lumen, Nanite-Features, Chaos Vehicles (bis Fahrzeug kommt), Mass | Mass lohnt bei 12 KI nicht |

## 5. Gelände in UE
- Landscape pro 500-m-Kachel aus 16-Bit-Heightmap (`export/unreal/<kachel>/*.r16`), Kandidaten 1 m (≈505²) und 2 m (≈253²).
- Boden-Layer: Gras, Wald, Moor/Ried, Sumpf/Nassboden, Aue/Ufer, Wasser, Weg. Jeder Layer bekommt ein **Physical Material** (Bremsung, Deckung, Sicht, Geräusch). Das Demo braucht Nassboden zwingend.
- **Zu prüfen:** Wie viele Layer pro Landscape-Komponente auf iOS tragbar sind (frühere Planung: 5 Layer). Erfahrungen aus dem Forum: Landscape ist auf Mobile teuer, Streaming von Heightmap/Weightmap-Texturen kann Ruckler erzeugen, und manche Teams sind auf Static Meshes in Kacheln ausgewichen. Das als Plan B im Test mitprüfen.
- **Culling/HLOD:** Landscape-Komponenten werden per Frustum und Occlusion gecullt. HLOD und Streaming sind laut Epic für Mobile gedacht, aber nicht automatisch schneller (ein Team berichtet schlechtere Werte mit World Partition). Darum **beide Wege** messen.
- Demo-Gebiet: 4 Kacheln um den Geisshof, reicht für den ersten Test.

## 6. Spielcode-Bausteine (Demo)
| Baustein | Aufgabe |
|---|---|
| `ASakuraCharacter` | Bewegung, Haltung, Waffe, Verwundungszustand (aufrecht, kampfunfähig, gefallen) |
| `UWoundComponent` | Treffer → Verwundung statt HP-Balken, Sanitäter-Frist (60 s) |
| `UWeaponComponent` | Hitscan zuerst, später Projektil mit Fall und Streuung, **auf dem Server** berechnet |
| `ASquad` / `USquadComponent` | 6 Mitglieder, Rollen, Befehlsliste, Formation später |
| `UCommand` (Data Asset) | Befehl als Daten: Typ, Ziel, Verhalten |
| `ASakuraAIController` | State Tree: Befehl ausführen, Deckung, Kontakt melden |
| `ATeamPlayerController` | Possession-Wechsel zwischen Squad-Mitgliedern, Karte öffnen |
| `UTacticalMapWidget` | Echtzeit-Karte, Positionieren, Befehle, Kontakt-Markierungen |
| `ALastManStandingGameMode` | Regeln aus Szenario, Sieg/Niederlage, Zeitlimit, Zone ab Minute 10 |
| `UScenarioSubsystem` | lädt Szenario-Datei (JSON/Data Asset), spawnt Squads an Startpunkten |
| `AGameState` | repliziert Timer, Zone, Squad-Zustand |

## 7. Content-Ordner (in `/Game`)
```
/Game/Sakura/
  Core/           GameMode, GameState, Controller, Subsystems
  Characters/     Basisfigur, Rollen, Animation
  Weapons/        Waffen-Datenassets
  AI/             State Trees, Perception-Konfiguration
  Commands/       Befehls-Datenassets
  UI/             Taktikkarte, HUD, Funkmeldungen
  World/Tiles/    Landscape-Kacheln pro Kachel-ID
  World/Materials/ Landscape-Material, Physical Materials
  World/Props/    Bäume, Hausmodule aus Blender (nur L3, spät)
  Scenarios/      demo_geisshof (Daten)
```

## 8. Technik-Test: was messen (vor dem Ausbau)
1. Leeres Mobile-Forward-Projekt, 4 Kacheln Landscape + Wald-Instanzen aufs iPad Air 5, Bilder pro Sekunde und Speicher.
2. Dasselbe mit Plan B (Kachel-Meshes statt Landscape).
3. 12 Figuren mit Platzhalter-KI auf dem Server: CPU/RAM auf dem Hostinger KVM 2.
4. TestFlight-Build mit der aktuellen Xcode-/SDK-Kombination (Risiko iOS 26 SDK).
5. Latenz aus der Schweiz (WLAN, Mobilfunk).
Erfolg: Entscheid Engine/Renderer, Landscape oder Meshes, World Partition ja/nein.

## Offen
- Welche UE-Version ist lokal installiert (Launcher oder Source)?
- Mac für iOS: Modell, macOS- und Xcode-Version?
- Steuerung auf dem iPad (Zielen per Touch) bleibt offen.
- Water-Plugin oder einfache Wasserflächen?
- State Tree oder Behavior Tree für die KI?
