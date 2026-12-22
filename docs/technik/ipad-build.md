# Aufs iPad bringen (Stand 01.12.2026, 09:30)

Die App «Operation Sakura» ist auf Christians iPad Air 5 installiert. Letzter Build: **01.12.2026, 09:27** mit `ipad_build_rt.sh` (1,0 GB, mit Reusstal und Piranha), installiert und gestartet. Spielbare Karten auf dem iPad: **Geisshöfe, Brückenkopf und Reusstal**.

## ⚠ Alle iPad-Builds mit Reusstal (seit 01.12.)
- Seit 30.11. 22:28 ist das Reusstal auf dem iPad freigegeben (`SakuraMaps::IsAvailable`-Sperre aufgehoben, Speicher ca. 4,4–4,5 GB von 5 GB, siehe `karte-reusstal`).
- 01.12. 02:51 hat ein Build mit `ipad_build_nur.sh` (nur `Geisshöfe+Brueckenkopf`) das Reusstal wieder vom iPad entfernt. Folge: Reusstal-Missionen (z. B. «heli») meldeten «The map specified on the commandline '/Game/Reusstal' could not be found», die App fiel ins Hauptmenü.
- Darum seit 01.12. 09:20: **`ipad_build.sh` und `ipad_build_nur.sh` bauen mit `-map=Geisshöfe+Brueckenkopf+Reusstal`** (Sicherungen `_sicherung_ipad_build_vor_reusstal.sh`, `_sicherung_ipad_build_nur_vor_reusstal.sh`). Neue Karten auch hier ergänzen.
- Test 01.12. 09:27: Mission «heli» (Reusstal, Piranha aufgesessen, 6 Mann) lädt in 2,5 s, Piranha fährt, Speicher 4,37 GB (746 MB frei), kein Jetsam.

## Skripte zum Testen (Gelaende/scripts)
- `ipad_start.sh "<URL>" <name>`: App beenden, mit URL starten (z. B. `"/Game/Reusstal?Mission=heli"`), nach 90 s Log holen. Ausgabe `_log/ipad_start_<name>.txt` und `_log/ipad_start_<name>_Sakura.log`, dazu JetsamEvents des Tages und ob die App noch läuft.
- `ipad_ls_missionen.sh`: listet und holt die Missionen auf dem iPad (`Documents/Sakura/Saved/Missionen`) nach `/tmp/ipad_missionen/`, Übersicht `_log/ipad_missionen.txt`.
- `ipad_heli_test.sh`: `ipad_build_rt.sh` + `ipad_start.sh` für «heli».
- `ipad_rt_test.sh` / `ipad_rt_start.sh`: dasselbe für `reusstal_test`.
- `?Mission=<name>` sucht zuerst in `Saved/Missionen` auf dem iPad (vom Spieler im Planer gespeichert), dann im Paket.
- Eine Neuinstallation (`devicectl device install app`) behält die Missionen im App-Container.

## Absturz «neue Mission mit Blackhawk» 30.11. (gelöst)
- Meldung: Jede neue Mission mit Blackhawk stürzt auf dem iPad ab.
- Ursache: **Nicht der Blackhawk, sondern die Karte Reusstal.** Alle abgestürzten Missionen lagen auf dem Reusstal. Die Karte wurde ganz geladen (8,5 × 8 km, kein Streaming), beim ersten Bild über 5 GB. iOS beendet die App (Jetsam, `per-process-limit`, 327'680 Seiten × 16 KB = 5,37 GB, Signal 9).
- Darum keine `.ips`-Absturzdatei der App. Hinweis steht nur in `JetsamEvent-*.ips` (systemCrashLogs). Das Unreal-Protokoll endet ohne Fehler beim ersten Spielbild.
- Zuerst Sperre im Code (`SakuraMaps::IsAvailable()` / `UnavailableReason()`, Planer, Briefing, `StartMission`). Danach Reusstal entlastet (`rt_leicht`, siehe `karte-reusstal`) und Sperre am 30.11. 22:10 aufgehoben (Sicherung `_sicherung/SakuraMaps_2026-11-30_vor_Freigabe_Reusstal.cpp`). Die Code-Pfade für gesperrte Karten bleiben für künftige Karten.

## Fehlersuche auf dem iPad (aus der Ferne)
- Logs holen: `xcrun devicectl device copy from --device <UDID> --domain-type appDataContainer --domain-identifier ch.stebler.operationsakura --source Documents/Sakura/Saved/Logs/Sakura.log --destination <Ziel>`.
- Missionen aufs iPad legen: `device copy to … --destination Documents/Sakura/Saved/Missionen/<name>.json`.
- Mission direkt starten und Konsole lesen: `xcrun devicectl device process launch --device <UDID> --terminate-existing --console ch.stebler.operationsakura -- "/Game/Brueckenkopf?Mission=<name>"`. Das `--` ist nötig, sonst liest devicectl die Spiel-Argumente als eigene Optionen.
- Starten geht nur bei entsperrtem iPad, sonst `launch 1 … Locked`.
- Systemprotokolle: `device info files --domain-type systemCrashLogs` und `device copy from --domain-type systemCrashLogs --source JetsamEvent-….ips`.
- Kopien der Protokolle vom 30.11.: `Gelaende/export/unreal/_log/ipad_crash/`.

## Missionen im iPad-Paket
- Ins Paket kommen nur Missionen aus `Sakura/Content/Missionen` (Verzeichnis `Missionen` als UFS gestaged, liegt im Pak). `Saved/Missionen` bleibt auf dem Mac.
- Seit 30.11. in `Content/Missionen` (aus `Saved/Missionen` kopiert): `geisshof_halten` (neue Fassung), `brueckenkopf_halten`, `brueckenkopf_kolonne` (Kolonne an der Reuss), `hinterhalt_waldrand`, `verkehr`, `bk_test_heli`, `bk_test_heli_ki`, `bk_test_eagle_fahren`, `bk_test_pinz`, `reusstal_test` («Reusstal: Brücke halten (Test)», Mittag + klar). Sicherung der alten Inhalte: `_sicherung/Missionen_Content_2026-11-30/`.
- Neue Missionen fürs iPad: im Planer speichern (landet in `Saved`), dann nach `Content/Missionen` kopieren und neu bauen. Auf dem iPad im Planer gespeicherte Missionen bleiben in `Documents/Sakura/Saved/Missionen` auf dem iPad (Stand 01.12.: u. a. `heli`, `heli_bk`, `heli_ohne`, `heli_pinz`, `reuss`, `neue_mission`).
- Die Kampagne «Nebel über der Reuss» ist noch nicht gebaut (nur Konzept).

## Build 30.11., 02:30–02:34 (mit Reusstal)
- `Gelaende/scripts/ipad_build_rt.sh` = `ipad_build_nur.sh` mit `-map=Geisshöfe+Brueckenkopf+Reusstal`. Gestartet von Claude aus der Blender-Sitzung im Hintergrund (`nohup`), ohne Terminal.
- `DefaultGame.ini`: Sperre `DirectoriesToNeverCook=/Game/Sakura/World/Reusstal` auskommentiert. Sicherung: `_sicherung/DefaultGame_2026-11-30_vor_Reusstal_iPad.ini`.
- Dauer 3 min 56 s Build, 29 s Installation und Start. Cook: 2'030 Pakete. App 1,1 GB (vorher 734 MB).
- Fern-Lake-Props (Lizenz noch nicht gekauft) sind im Reusstal und in den anderen Karten drin. Für den eigenen Testbuild ok, vor TestFlight klären (`vegetation-fernlake`).

## Bauen: `ipad_build_nur.command`
- Im Finder `Gelaende/scripts/ipad_build_nur.command` öffnen (Doppelklick oder Ablage → Öffnen). Ruft `ipad_build_nur.sh` auf (seit 01.12. mit Reusstal).
- Unterschied zu `ipad_build.sh`: **schliesst und öffnet den Editor nicht** (stört parallele Commandlet-Arbeit wie `rt_job.sh` nicht) und **spielt bei Build-Fehler nichts auf** (`ABBRUCH` im Protokoll).
- Dauer: ca. 4 min Build, dann 25–30 s Installation und Start.
- **Das Terminal-Fenster offen lassen**, bis «fertig» erscheint. Am 30.11. um 01:41 ging ein Build verloren: Das Skript war weg, der Cook-Prozess `UnrealEditor-Cmd` lief verwaist weiter und musste in der Aktivitätsanzeige beendet werden. Vor einem neuen Build prüfen, dass kein alter `UnrealEditor-Cmd` hängt.
- Protokolle: `_log/ipad_build.txt` (Kurzfassung), `_log/ipad_uat.log` (volle UAT-Ausgabe, Kopie von `/tmp/ipad_uat.log`).

## Cook-Fehler 30.11., 01:34
- `ExitCode=25 (Error_UnknownCookFailure)`, `LogSerialization: Error: Failed to load payload …` bei `SM_RT_Geb_K_*` unter `/Game/Sakura/World/Reusstal`.
- Ursache: Eine andere Sitzung erzeugte gleichzeitig die Karte «Reusstal». `DirectoriesToAlwaysCook=/Game/Sakura` zog die halbfertigen Assets in den Cook.
- Lehre: nicht bauen, während Commandlets Assets schreiben.

## Build 30.11., 01:26–01:30 (Blackhawk)
- `heli_textur_ipad.command` → `heli_textur_ipad.sh`: Editor schliessen, `395_blackhawk_textur.py` (Textur neu importieren), danach `ipad_build.sh`.
- Start aus der Ferne scheiterte zuerst («profile has not been explicitly trusted»). Abhilfe: auf dem iPad Einstellungen → Allgemein → VPN & Geräteverwaltung → Entwickler-App vertrauen; iPad entsperren.

## Wie Claude Builds startet
- Weg 1: `.command`-Datei ablegen und im Finder öffnen (Claude kann im Terminal nicht tippen). Weitere: `log_holen.command` (kopiert `/tmp/ipad_uat.log` nach `_log`).
- Weg 2 (seit 30.11., 02:30): aus der laufenden Blender-Sitzung (Blender-MCP) `subprocess` mit `nohup sh …/ipad_build_nur.sh &` starten und `_log/ipad_build.txt` abfragen. Nie blockierend warten (Blender-MCP fällt nach ~2 min aus).
- Vor dem Start prüfen: `pgrep -fl "UnrealEditor.app/Contents/MacOS/UnrealEditor|UnrealEditor-Cmd|AutomationTool|RunUAT"` (nicht nur `UnrealEditor`, das trifft auch `UnrealEditorServices`).
- Nutzt Christian eine App im Vollbild, nimmt der Finder im Hintergrund keine Eingaben an; dann braucht es die Vollbildsteuerung (Christian bestätigt).

## Voraussetzungen (einmalig, erledigt)

- **Xcode:** Version 27.2, Apple-ID angemeldet (Gratis-Konto «Personal Team», Team-ID `X5JKSXD3KX`). Das Zertifikat «Apple Development» ist angelegt (Settings → Apple Accounts → Personal Team → Manage Certificates → +).
- **Unreal-Engine:** Im Epic Games Launcher ist für Engine 5.8.4 unter Optionen die Zielplattform **iOS** installiert (1.3 GB). Der Launcher wartet, solange noch Unreal-Prozesse laufen, auch `UnrealTraceServer` und alte `CrashReportClient`.
- **iPad:** Entwicklermodus an (Einstellungen → Datenschutz & Sicherheit), am Kabel, UDID `00008103-001A449434B8A01E`. Speichergrenze pro App laut Jetsam: 5 GB.
- **Erster Start mit Gratis-Konto:** Auf dem iPad unter Einstellungen → Allgemein → VPN & Geräteverwaltung der Entwickler-App vertrauen.
- **Gratis-Konto: Die App läuft 7 Tage**, danach neu aufspielen (nächstes Mal bis ca. 8.12.).

## Projekteinstellungen

- **`DefaultEngine.ini`:**
  - Abschnitt `[/Script/IOSRuntimeSettings.IOSRuntimeSettings]`: `BundleIdentifier=ch.stebler.operationsakura`, `bAutomaticSigning=True`, `IOSTeamID`, nur iPad, Querformat, `MinimumiOSVersion=IOS_17`.
  - Dazu `[/Script/MacTargetPlatform.XcodeProjectSettings]` (modernes Xcode, automatische Signatur).
  - `GameDefaultMap=/Game/Geisshöfe.Geisshöfe`.
- **`DefaultGame.ini`:**
  - `DirectoriesToAlwaysCook` für `/Game/Sakura`, `/Game/Characters` und `/Game/Weapons`, weil vieles nur per Code geladen wird.
  - `DirectoriesToAlwaysStageAsUFS` für `Missionen`, `Fonts` und `Strassen` (Strassennetz der KI-Fahrer).
  - `DirectoriesToNeverCook`: Blackhawk-Sperre und Reusstal-Sperre auskommentiert (30.11.).

## Die Befehle im Skript

1. **Bauen, Inhalte aufbereiten, packen:**
   `RunUAT.sh BuildCookRun -project=<P>/Sakura.uproject -noP4 -utf8output -platform=IOS -clientconfig=Development -target=OperationSakura -build -cook -map=Geisshöfe+Brueckenkopf+Reusstal -stage -pak -package`
   Ergebnis: `Sakura/Binaries/IOS/OperationSakura.app`.
2. **Aufspielen:** `xcrun devicectl device install app --device <UDID> <P>/Binaries/IOS/OperationSakura.app`
3. **Starten:** `xcrun devicectl device process launch --device <UDID> ch.stebler.operationsakura`

Das alte `ipad_build.sh` (Editor zu/auf) gibt es weiter. Achtung: Es spielt auch bei Cook-Fehler die alte `.app` auf.

## Stolpersteine

- **`-deploy` von Unreal scheitert:** Das mitgelieferte `idevice_id` ist ein Intel-Programm («Bad CPU type»). Darum Schritt 2 mit `devicectl`.
- **Gerät nicht registriert:** Unreal ruft `xcodebuild` ohne Geräte-Registrierung auf. Meldet Xcode «Your team has no devices», einmal denselben `xcodebuild`-Aufruf mit `-destination "id=<UDID>" -allowProvisioningUpdates -allowProvisioningDeviceRegistration` laufen lassen.
- **Keine gültige Identität angezeigt:** `security find-identity` zeigt «0 valid identities», signiert wird trotzdem.
- **Gleichzeitige Arbeit an anderen Karten** kann den Cook abbrechen (siehe oben).
- **Absturz ohne Absturzdatei:** zuerst nach `JetsamEvent-*.ips` suchen (Speicher).
- **Karte fehlt im Build:** Log zeigt `Failed to enter /Game/<Karte>` und auf dem iPad einen Dialog «map … could not be found». `-map=` im Buildskript prüfen.

## Offen

- Reusstal-Speicherreserve knapp (ca. 600–750 MB). Bei Bedarf Streaming um den Spieler, Gebäude-LODs/HLODs (`reusstal-streaming`).
- `M_FL_Fels` (Fern-Lake-Felsen) kompiliert auf iOS nicht (Standardmaterial).
- Bildrate Brückenkopf (Umgebung, 24 Strassenlampen-Lichter in der Nacht, rund 180'000 Grasbüschel, Blackhawk-Rumpf mit 56'000 Dreiecken), Touch-Steuerung mit mehreren Fingern, Menüs per Touch.
- Das Luftbild des Brückenkopfs (8192 × 4096), das Luftbild des Reusstals (8192²) und die Landeskarten sind für das iPad gross.
- App-Symbol und Startbild sind die Unreal-Vorgaben.
