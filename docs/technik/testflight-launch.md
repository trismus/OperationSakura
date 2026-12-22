# TestFlight für Freunde (Etappe 2 des Launch-Boards, 24.11.2026)

Ergänzt `ipad-build`. Launch-Board: Whiteboard «Operation Sakura – Launch», vier Etappen: eigenes iPad (erledigt) → TestFlight → Multiplayer-Server → App Store.

## Stand 05.12.2026, 04:25 – Build .46 im Test

- **Build .46** (zwölf neue Figuren aus der Meshy-Community mit Rig v5b, Sanität mit Kampfunfähigkeit, Sanitäter und Medipack, dazu alle Änderungen anderer Sitzungen seit Build .40; siehe `figuren-v5-meshy-community`, `figuren-v5b-rig-qualitaet`, `sanitaet-kampfunfaehig-medipack`): Archiv 05.12., 04:11, Upload 04:14, Verarbeitung ca. 8 Min., Gruppe «Freunde» hinzugefügt, sofort «Im Test», 3 Einladungen. Tester automatisch benachrichtigt.
- «Was soll getestet werden?»: Zwölf neue Figuren mit überarbeiteter Haltung. Sanität: kampfunfähig ab 10 % Leben, 90 Sekunden Frist, Knöpfe VERSORGEN und MEDIPACK, Anzeige in Squad-Leiste und Karte, eigener Sanitäter, Bildrate und Abstürze. Mit dem Hinweis, dass die Sanität auf dem iPad noch nicht geprüft ist.
- **Achtung:** Die Sanität war beim Upload nur auf dem Mac geprüft (Fotoparade und Testmission). Auf dem iPad war der Entwicklungsbuild von 01:31 installiert und gestartet, das Spiel selbst nicht geprüft.
- Ablauf ohne Christian: `Gelaende/scripts/009_testflight.sh` (Build, Archiv suchen, Export-plist schreiben, Upload), Protokoll `Gelaende/export/unreal/_log/testflight_lauf.txt`. App Store Connect im Chrome des Mac (Browser 1).
- Die Builds .41 bis .45 sind nicht in TestFlight (Zähler von anderen Builds verbraucht).

## Stand 04.12.2026, 00:45 – Build .40 im Test

- **Build .40** (neues Briefing mit Quartett-Karten und Comic-Portraits, Ausrüstung je Figur mit Magazinen, Missionsplaner v2 mit Squad-Planer, Namen Rebeka und Matzenmüller; siehe `briefing-quartett-karten` und `missionsplaner-v2-layout`): Archiv 03.12., 22:54, Upload 04.12., 00:32, Verarbeitung ca. 10 Min., Gruppe «Freunde» hinzugefügt, sofort «Im Test», 3 Einladungen. Tester automatisch benachrichtigt.
- «Was soll getestet werden?»: Neues Briefing: Squad als Karten mit Portraits, Waffen, Magazine, Granaten und Rauch je Figur wählen, Karte gross öffnen. Missionsplaner im neuen Layout mit Squad-Planer (Ausrüstung je Figur). Neue Namen: Rebeka und Matzenmüller.
- Vorher auf Christians iPad (Entwicklungsbuild 03.12., 22:32) geprüft: «läuft alles prima».
- **Upload-Fehler 03.12., 17:55 und 22:54:** `exportArchive Failed to Use Accounts – App Store Connect access for "X5JKSXD3KX" is required`. Die Anmeldung in Xcode war abgelaufen. Christian hat sich in Xcode → Settings → Accounts neu angemeldet, danach ging der Upload. Das Archiv von 17:51 (Build .39, andere Sitzung) wurde nie hochgeladen.

## Stand 03.12.2026, 16:05 – Build .35 im Test

- **Build .35** (Ausrüstung im Briefing auch bei vorgegebenem Squad, Spielstand in `Saved/Spielstand.json`, alte Test-Missionen nach `Saved/Missionen/_alt`; siehe `missionsreihe-freischaltung` und `waffen-ausruestung-wahl`): Archiv 15:47, Upload 15:52, Verarbeitung ca. 8 Min., Gruppe «Freunde» hinzugefügt, sofort «Im Test». Tester automatisch benachrichtigt.
- «Was soll getestet werden?»: Ausrüstung im Briefing wechseln, nach dem nächsten Update prüfen, ob freigeschaltete Missionen noch offen sind. Hinweis an die Tester: Der bisherige Kampagnenstand geht mit diesem Update ein letztes Mal verloren.
- Dazwischen Build .33 (03.12., 11:51, Ausrüstungswahl mit fünf Knöpfen, «Im Test»).
- Ablauf komplett ohne Christian: Build und Upload aus der Blender-Sitzung, App Store Connect im Chrome des Mac (Browser 1, angemeldet).

## Stand 03.12.2026, 09:10 – Build .32 im Test

- **Build .32** (03.12., Werfer, Mörser-Zielhilfe, zerstörbare Fahrzeuge, siehe `waffen-system`): gebaut 08:55, hochgeladen 08:58, Verarbeitung bei Apple ca. 8 Min., der Gruppe «Freunde» zugewiesen, sofort «Im Test» ohne neue Beta-Prüfung. Tester werden automatisch benachrichtigt.
- «Was soll getestet werden?»: Raketenwerfer gegen Fahrzeuge, Mörser (Flugbahn, Ziel per Fadenkreuz oder Karte), Handgranaten, Bildrate und Abstürze.
- **Achtung:** Die neuen Waffenfunktionen waren beim Upload nur auf dem Mac geprüft, nicht auf dem iPad.
- **Neu: Upload ohne Xcode-Organizer** (siehe «Ablauf für Updates»).

## Stand 02.12.2026, 19:00 – TestFlight läuft

- **Öffentlicher TestFlight-Link:** https://testflight.apple.com/join/kJa8mkZC (Gruppe «Freunde», extern, offen für alle, Limit 20 Tester).
- **Build .23** (01.12.): Beta-Prüfung bestanden, «Im Test». Stand 02.12. abends: 2 Installationen, 5 Sitzungen, keine Abstürze.
- **Build .30** (02.12., Update mit Kampagne 8 Missionen und Übungsplatz): hochgeladen 18:29, der Gruppe «Freunde» zugewiesen, sofort «Im Test» ohne neue Beta-Prüfung. «Was soll getestet werden?»: Kampagne, Übungsplatz, Missionen 6 und 7 (Speicher auf dem iPad).
- **Gruppen:** intern «Entwickler» (nötig, damit Apple externe Gruppen erlaubt; noch keine Tester, automatische Verteilung an), extern «Freunde».
- **Apple Developer Program aktiv:** Einzelperson, Team-ID `X5JKSXD3KX` (dieselbe ID wie das frühere Gratis-Team), Jahresbeitrag CHF 109, Verlängerung 01.12.2027.
- **Bundle-ID `ch.stebler.operationsakura`:** existiert im Team (von Xcode beim ersten iPad-Build angelegt). Keine Capabilities.
- **App in App Store Connect:** «Operation Sakura», iOS, Deutsch, SKU `operationsakura`, App-ID 6841225271. Die App-Store-Version 1.0 ist nur ein Platzhalter, nichts eingereicht.
- **App-Symbol und Startbild im Projekt:** `Sakura/Build/IOS/Resources/Assets.xcassets/AppIcon.appiconset/AppIcon_1024.png` und `Sakura/Build/IOS/Resources/Graphics/LaunchScreenIOS.png`. Unreal nimmt beide aus dem Projekt (im Archiv geprüft). Generator: `_tools/icon/make_icon.py`.
- **Build-Skript:** `Sakura/build_ios_testflight.sh` (Shipping, `-distribution -archive`, Karten Geisshöfe, Brückenkopf, Reusstal). Archiv nach `~/Operation Sakura/_archiv/IOS` und in den Xcode-Organizer. Dauer ca. 5 Min. Build-Nummer zählt Unreal selbst hoch (`58902052.0.N`). Am Schluss prüft das Skript die `UsageDescription`-Einträge.
- **Upload 1 (Build .19) abgelehnt:** Fehler 90683, `NSCameraUsageDescription` fehlt. Behoben mit `AdditionalPlistData` in `DefaultEngine.ini` (Kamera, Mikrofon, Fotos, Fotos hinzufügen). Sicherung der alten Config in `Sakura/_sicherung/`.
- **Datenschutzseite live:** https://zentralesakura.systems/datenschutz (Quelle `Server/seiten/datenschutz.md`, `build_site.py` baut `seiten/*.md` als Einzelseiten, Link im Footer). Offen: Serverstandort und Löschfrist für Spielereignisse nicht genannt. `build_site.py` löscht `site/` vor dem Bau; das scheitert in der Claude-Shell ohne Löschrecht, darum dort in einem Arbeitsordner bauen und mit rsync hochladen.
- **Testinformationen in App Store Connect:** Beta-Beschreibung (DE), Feedback-E-Mail, Datenschutz-URL, Kontakt, Prüfanmerkungen (EN), keine Anmeldung nötig.

## Ablauf für Updates (seit 03.12. ohne Xcode-Klicks)
0. Seit 05.12. erledigt `bash ~/"Operation Sakura"/Gelaende/scripts/009_testflight.sh` die Schritte 1 und 2 in einem Lauf (fertig bei `ALLES_ENDE` in `_log/testflight_lauf.txt`, ca. 8 Min.).
1. Build: `bash ~/"Operation Sakura"/Sakura/build_ios_testflight.sh`. Claude kann das selbst aus der Blender-Sitzung starten (`nohup … &`, mit `LANG=en_US.UTF-8`), Protokoll `Sakura/ios_testflight_log.txt`, fertig bei `SAKURA_TESTFLIGHT_RESULT: 0`. Vorher prüfen, dass kein Build läuft (`pgrep -fl "UnrealEditor-Cmd|AutomationTool|RunUAT|xcodebuild"`). Der offene Editor stört nicht (Build .40 lief mit offenem Editor).
2. Upload per Kommandozeile: `xcodebuild -exportArchive -archivePath "<neues .xcarchive in _archiv/IOS>" -exportOptionsPlist /tmp/tf_export.plist -exportPath /tmp/tf_export -allowProvisioningUpdates`. Die plist enthält `method=app-store-connect`, `destination=upload`, `teamID=X5JKSXD3KX`, `signingStyle=automatic`. Dauer ca. 3 Min., Ergebnis «Upload succeeded», Protokoll `Sakura/ios_testflight_upload.txt`. Nutzt das in Xcode angemeldete Konto. Meldet der Upload «Failed to Use Accounts», muss Christian sich in Xcode → Settings → Accounts neu anmelden.
3. Nach ca. 10–20 Min. in App Store Connect (Chrome auf dem Mac, Christian muss angemeldet sein): Build öffnen, «Was soll getestet werden?» setzen und sichern, «Gruppe hinzufügen» → «Freunde» → «Weiter» → «Zur Prüfung übermitteln». Folge-Builds gehen sofort in den Test.
- Alter Weg (Xcode-Organizer → «Distribute App») geht weiterhin.

## Lehren
- Xcode speichert den Team-Status zwischen. Nach der Freischaltung des bezahlten Programms zeigte der Organizer «Personal Team» und die Verteilung scheiterte. Lösung: Xcode → Settings → Accounts öffnen bzw. Xcode neu starten.
- Die Anmeldung in Xcode (für den Kommandozeilen-Upload) läuft ebenfalls ab (03.12. abends). Erkennbar an «Failed to Use Accounts».
- Externe Gruppen erscheinen in App Store Connect erst, wenn es eine interne Gruppe gibt.
- Der Assistent «Builds hinzufügen» setzt beim ersten Mal «Anmeldung erforderlich» und füllt die Apple-ID ein. Häkchen entfernen.
- Claude darf in Xcode und Terminal nur klicken (keine Menüs, keine Eingaben). Bei gesperrtem Mac oder Xcode auf einem anderen Space neben einer Vollbild-App kann Claude nicht klicken. Die Xcode-Freigabe verfällt nach 2 h ohne Aktivität. Der Kommandozeilen-Upload umgeht das.
- Die Anmeldung bei App Store Connect im Chrome läuft nach einigen Stunden ab; Christian meldet sich neu an.
- Sind mehrere Chrome-Browser verbunden (macOS, Windows), muss Christian zuerst den Browser wählen (App Store Connect: Browser 1, macOS).
- Upload-Warnung «Upload Symbols Failed» für `MarketplaceKitWrapper.framework` ist harmlos (nur Crash-Symbole).
- iOS behält `GameUserSettings.ini` nicht über Updates (Ordner `Saved/Config/IOS` leer). Eigene Werte darum in `Saved/Spielstand.json` (seit Build .35).

## Nächste Schritte
1. Feedback und Abstürze in TestFlight beobachten: Build .46 (neue Figuren, Sanität), weiterhin Missionen 6 und 7 auf dem iPad (Speicher).
2. Sanität auf dem iPad prüfen: Knöpfe VERSORGEN und MEDIPACK, Squad-Leiste, Karte.
3. Prüfen: Bleibt `Spielstand.json` über das Update erhalten (Kampagnenstand)?
4. Offen aus `ipad-build`: Bildrate und Touch auf dem iPad prüfen.
