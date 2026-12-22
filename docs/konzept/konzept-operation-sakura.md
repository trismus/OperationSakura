# Operation Sakura – Konzept v0.7

## Vision
Taktischer Mil-Sim-Shooter im Stil von Operation Flashpoint: grosse offene Welt, verwundbarer Spieler, Squad-Führung, glaubwürdige Ballistik, Fahrzeuge, Missionseditor. Fokus auf Atmosphäre und visuelle Schönheit.

## Rahmen
- **Solo-Projekt** (ein Entwickler).
- **Start mit einer einzigen Operation** als Vertical Slice, danach erweitern.
- **Von Anfang an Multiplayer** (2 bis 4 Spieler) und ein **Missionseditor**.
- **Erste Operation: Rebellen.**

## Plattform (Entwurf, neu in v0.6)
- **Zielplattform: iPad.** Das Spiel soll in erster Linie mit Freunden gespielt werden, die schon PUBG Mobile auf dem iPad spielen.
- **Referenzgerät: iPad Air 5. Generation** (M1, nach bisherigem Wissen 8 GB RAM, noch zu prüfen).
- PUBG Mobile läuft auf Unreal Engine 4 und dient als Massstab für Grafik und Framerate auf diesen Geräten.
- Engine: **Unreal Engine 5 mit Mobile-Renderer** (Entwurf). Nach bisherigem Wissen ohne Lumen und ohne vollwertiges Nanite auf iOS: Licht gebacken, LODs, Instancing und Culling. Noch zu prüfen.
- Steuerung: Touch (die Taktikkarte passt dazu), dazu Controller und Maus/Tastatur am iPad. Zielen per Touch ist die offene Frage.
- Entwicklung und Verteilung: iOS-Builds brauchen einen Mac mit Xcode und einen Apple-Developer-Account, Verteilung an Freunde per TestFlight. Noch zu prüfen.
- **Erster Schritt: Technik-Test.** Landscape, Bäume und Häuser aus Blender in einem leeren UE5-Projekt mit Mobile-Renderer aufs iPad bringen und die Framerate messen. Danach wird die Engine-Frage entschieden.
- Hinweis: Das Gelände aus Blender (rund 11'500 Bäume, 10'700 Hausmodule, Landscape mit 5 Layern) muss voraussichtlich für Mobile deutlich schlanker werden.

## Server (Entwurf, neu in v0.7)
- **Dedicated Server** (serverautoritativ): Der Server berechnet Treffer, KI und Missionslogik, die iPads sind reine Clients. Kein Listen-Server auf dem iPad, weil KI, Ballistik und Rendering den M1 zu stark belasten würden.
- **Hardware: Hostinger VPS KVM 2**, Ubuntu 26.04 LTS, Standort Deutschland, 100 GB Platte. Eine laufende Paperclip-Installation kann entfernt werden, um Platz und Rechenleistung freizumachen. 2 vCPU und 8 GB RAM sind noch zu prüfen (`nproc`, `free -h`).
- Build: Linux-Dedicated-Server aus UE5, per Cross-Compile von Windows. Betrieb als `systemd`-Dienst.
- Netz: UDP-Port 7777 (UE-Standard) in der Hostinger-Firewall und mit `ufw` freigeben. Verbindung über feste Adresse oder Lobby-Code, kein Matchmaking-Dienst nötig.
- Im Technik-Test messen: CPU- und RAM-Last durch 6er-Squads, Gegnerwellen und Ballistik (reichen 2 Kerne?) sowie die Latenz von der Schweiz aus über WLAN und Mobilfunk. Bei Bedarf auf einen grösseren Plan wechseln.

## Setting
- Jahr 2030, nach dem Zusammenbruch der bekannten Weltordnung.
- Schauplatz: die Schweiz, **nie namentlich genannt** (fiktive Ortsnamen/Bezeichnungen im Spiel, reale Topografie als Vorlage).
- Zwei Seiten: die **Regierungsmacht** und die **Rebellen**.

## Spielerrolle
- Teamleiter eines **6-köpfigen Squads** (Spieler + 5 KI-Mitglieder), Details siehe `squad-design`.
- Erste Operation: **Rebellen** (Regierungsseite später).

## Gameplay: Mischung aus Strategie und Shooter
- Vorbilder: Operation Flashpoint (Taktik, Squad) und PUBG (Schiessgefühl, Weite).
- **Tempo ruhig, nicht hektisch.** Planung auf der Karte, Shooter-Momente bewusst gesetzt.
- **Taktikkarte in Echtzeit** (keine Pause): Die Welt läuft weiter, während der Spieler Befehle gibt. Das passt auch zum Multiplayer.
- **Taktikkarte:** Team auf der Karte positionieren und Befehle geben, z. B. einen Sektor scannen, bei Sichtkontakt melden, bei Bedarf angreifen.
- **Teamwechsel:** Der Spieler kann jederzeit in die Person eines Squad-Mitglieds wechseln und selbst steuern.
- Spielschleife: Karte öffnen und positionieren → Befehle geben → Team führt aus, Spieler beobachtet → bei Bedarf in ein Teammitglied wechseln und eingreifen → Kontakt melden, angreifen oder Stellung halten → zurück zur Karte.
- **Erstes Szenario:** Stellung halten oder Capture the Flag.
- Offene Gestaltungsfrage durch Echtzeit: Der Spieler ist verwundbar, während er auf die Karte schaut (z. B. Karte nur als Taschengerät/Funkgerät in der Spielwelt, nicht als Pause-Bildschirm).

## Multiplayer (von Anfang an, 2 bis 4 Spieler)
- **Koop:** Mitspieler übernehmen Squad-Plätze, die sonst die KI hat (Prinzip noch offen, siehe unten).
- **PvP:** Seite gegen Seite, z. B. Capture the Flag.
- Technik: serverautoritativ und replizierbar von Tag 1 an (UE5-Replikation), Dedicated-Server-fähig, siehe Abschnitt Server. Replikation von KI, Ballistik und Teamwechsel früh testen.
- Hinweis: Das ist für ein Solo-Projekt der grösste Aufwandstreiber. Inhalte klein halten (eine Operation), Technik sauber.
- Prinzip (später klären): Jeder Spieler führt sein eigenes Squad, Zusammenspiel über geteilte Karte, Markierungen und Funk statt fester Hierarchie.

## Missionseditor
- Missionen als **Daten** (Einheiten, Wegpunkte, Trigger, Ziele, Briefing), nicht im Code.
- Erste Operation wird bereits mit dem Editor gebaut.
- Taktikkarte und Editor-Ansicht teilen sich dieselbe Karte.
- Später: Skripting, Kampagnen, Teilen mit anderen.

## Arsenal (heutige Zeit, keine Zukunftstechnik)
- Schweizer Armee
- US- und europäische Waffen
- Russische Waffen
- Rebellen zusätzlich: **Molotow-Cocktails** und **improvisierte Waffen/Mittel**
- Offen: Verteilung der Ausrüstung auf die beiden Fraktionen. Für die erste Operation reicht das Rebellen-Arsenal.

## Design Pillars (Entwurf)
1. Verletzlichkeit: wenige Treffer entscheiden, keine Heldenfantasie.
2. Weite und Orientierung: Karte, Kompass, Gelände lesen.
3. Kameradschaft: Squad-Befehle, Verluste haben Gewicht.
4. Schönheit des Verfalls: eine vertraute Landschaft, gezeichnet vom Zusammenbruch.
5. Ruhe und Kontrolle: Taktik vor Hektik.

## Erste Karte
- Ort: **8966 Oberwil-Lieli** (Freiamt, Kanton Aargau) und Umgebung.
- Vorlage: swisstopo-Daten (Höhenmodell swissALTI3D, Luftbild swissimage, Vektordaten swissTLM3D) – Nutzungsbedingungen/Lizenz vor Verwendung prüfen.
- Ziel: topografisch nah am Original, Ortsnamen fiktionalisiert.

## Offene Fragen
- Stellung halten oder Capture the Flag für die erste Operation?
- Wie wird die Taktikkarte in Echtzeit "ruhig" (Taschengerät/Funkgerät statt Menü)?
- Verteilung der Waffen auf die Fraktionen.
- Engine: UE5 mit Mobile-Renderer als Entwurf, Entscheid nach dem iPad-Technik-Test.
- Zielen und Steuerung auf dem iPad (Touch, Controller, Maus/Tastatur).
- Reicht der Hostinger KVM 2 für Server-KI und Ballistik (CPU/RAM messen)?
- Kartengrösse (z. B. 4x4 km um Oberwil-Lieli) für den Vertical Slice, auf dem iPad eher kleiner.
- Multiplayer-Prinzip: eigenes Squad pro Spieler, Zusammenspiel ohne Hierarchie.

## Vertical Slice (= erste Operation)
Geländeausschnitt rund um Oberwil-Lieli, 1 Mission mit Mini-Editor gebaut, 6er-Squad der Rebellen mit Taktikkarte (Echtzeit) und Grundbefehlen, Teamwechsel, wenige Waffen aus dem Arsenal, 1 Fahrzeug, eine gegnerische Patrouille, spielbar zu zweit bis viert auf dem iPad.
