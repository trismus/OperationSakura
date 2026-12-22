# Unreal-MCP und Projekt-Config auf pc-b-ro (Stand 17.11.2026, 01:40)

## Ist-Zustand
- Engine: **UE 5.8** (Epic Launcher), `C:\Program Files\Epic Games\UE_5.8`. Der Entwurf in `unreal-setup.md` ging noch von 5.7 aus. Die dort genannten iOS-26-SDK-Probleme stammen aus Meldungen zu 5.7.x und müssen für 5.8 neu geprüft werden.
- Projekt: `C:\Users\admin\Documents\OperationSakura\Sakura\Sakura.uproject` (C++, Modul `OperationSakura`, BuildSettingsVersion V7). Aus dem Template «Blank» entstanden (Redirects `TP_Blank`).
- Plugin: chongdashu/unreal-mcp, kopiert nach `Sakura\Plugins\UnrealMCP`. Server lauscht auf 127.0.0.1:55557.
- **Verbindung getestet:** `get_actors_in_level` liefert die Actors des leeren Levels (WorldSettings, Brush, DefaultPhysicsVolume und so weiter).
- Python-Server: `Documents\OperationSakura\unreal-mcp\Python` (über `uv`), Config `Documents\OperationSakura\.mcp.json`.
- Toolchain: Visual Studio Build Tools 2022 (C++, Win11 SDK, .NET 4.8).

## Anpassungen am Plugin für UE 5.8
- `ANY_PACKAGE` ersetzt durch `FindFirstObject<UClass>(X)` (Blueprint- und BlueprintNode-Commands).
- `BufferSize` in `MCPServerRunnable.cpp` in `MCPDefaultBufferSize` umbenannt.

## Config gesetzt (17.11.2026)
Backups der Originale: `Sakura\Saved\ConfigBackup_20261117\`.

`Config/DefaultEngine.ini`
- Rendering: `r.AllowStaticLighting=True`, Lumen aus (`r.DynamicGlobalIlluminationMethod=0`), Reflexionen auf Screen Space (`r.ReflectionMethod=2`), Ray Tracing aus, Virtual Shadow Maps aus (`r.Shadow.Virtual.Enable=0`), Mesh Distance Fields aus, Nanite aus (`r.Nanite.ProjectEnabled=False`).
- Physical Surfaces: SurfaceType1 bis 7 = Gras, Wald, Moor, Sumpf, Aue, Wasser, Weg (für die Landscape-Layer, siehe `gelaende-pipeline`).
- Kollision: Trace-Kanal `Weapon` (ECC_GameTraceChannel1, blockiert standardmässig).
- Netzwerk: `NetServerMaxTickRate=30` im IpNetDriver.
- iOS: nur Querformat (Landscape links und rechts).

`Config/DefaultGame.ini`: ProjectName «Operation Sakura», ProjectVersion 0.1.0.

`DefaultInput.ini` blieb unverändert: Enhanced Input ist schon als Standard-Input-Klasse gesetzt.

Nicht verändert: Windows-RHI (DX12, SM6) und Target Hardware (Desktop/Maximum), damit der Editor auf dem PC weiter normal läuft.

## Wichtig beim Editor
Die Renderer-Einstellungen wirken erst nach **Neustart des Editors** (Shader werden neu kompiliert). Vorher im Editor keine Projekteinstellungen speichern: Der laufende Editor könnte sonst seine alten Werte zurückschreiben. Nach dem Neustart muss die MCP-Verbindung (Port 55557) wieder stehen.

## Nicht gesetzt, weil ungeprüft
- Anti-Aliasing-Methode für Mobile: Werte der Cvar nicht verifiziert (laut UE-5.7-Notes ist `r.Mobile.AntiAliasing=5` SMAA). Wahl im iPad-Test.
- Minimale iOS-Version: Standard der Engine belassen.
- `DeviceProfiles.ini` für das iPad Air 5: erst anlegen, wenn das Gerät einmal gelaufen ist und der Profilname bekannt ist.
- Plugins State Tree, Gameplay State Tree, PCG: Namen für 5.8 noch bestätigen, dann im Editor unter Plugins aktivieren.
- Build.cs-Module (AIModule, GameplayTags, NetCore): kommen mit dem ersten C++-Code.

## Offen
- Editor neu starten, Verbindung erneut testen.
- Leeres Spiel-Level anlegen (aktuell Template-Standardkarte `/Engine/Maps/Templates/OpenWorld`).
- Mobile-Preview im Editor einschalten und Material-Compile prüfen.
- Claude Desktop: Eintrag manuell in `claude_desktop_config.json` nötig.
