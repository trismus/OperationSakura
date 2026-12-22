# Server und Mehrspieler: was zu entwickeln ist (Entwurf v0.1, 20.11.2026)

Baut auf `konzept-operation-sakura` (Abschnitte Multiplayer und Server), `unreal-setup`, `applikation-menue-briefing-squads`, `missionsplaner` und `ipad-steuerung-und-gui` (Lobby-Mockup) auf. Die Einschätzung stützt sich auf die Projektdokumente, nicht auf eine Durchsicht des Codes. Nichts davon ist gebaut.

## Entscheide von Christian (20.11.2026)
1. **Koop und PvP sind beide essenziell.** Man kann zusammen kämpfen oder gegeneinander.
2. **Beide Parteien sind spielbar** (Rebellen und Regierungsmacht).

Damit ist das offene Multiplayer-Prinzip aus dem Konzept («später klären») entschieden. Im Konzept steht noch der alte Text und ist nachzuziehen.

## Folgen für das Modell
- Ein Match besteht aus **Squads**. Jedes Squad hat eine **Seite** und **Plätze** (eine Figur pro Platz). Jeder Platz gehört entweder einem Spieler oder der KI.
- Koop und PvP sind dann nur verschiedene Belegungen derselben Mission: gleiche Seite = Koop, verschiedene Seiten = PvP, beides gemischt ist möglich (2 gegen 2 mit KI als Rest).
- Das Missionsformat kennt `seite` und `spielbar` pro Squad schon. Heute gibt es aber **genau ein spielbares Squad (Rebellen)**. Das muss auf beliebig viele spielbare Squads beider Seiten erweitert werden.
- Im Planer rückt der Punkt «Spieler auf der Seite der Regierung, PvP» von «später» nach «Pflicht».
- Siegbedingungen und Ziele gelten **pro Seite** und müssen für beide Seiten gleich ausdrückbar sein.
- Die Lobby wählt Seite und Platz. Plätze ohne Spieler bleiben KI. Annahme: 2 bis 4 Spieler (wie im Konzept).
- Content: Die Regierungsseite braucht spielbare Figuren, Waffen und Animationen. In der ersten Operation ist nur das Rebellen-Arsenal vorgesehen.

## Arbeitspakete
### A. Mehrspieler im Spiel (zuerst, geht im Editor mit Dedicated Server und zwei Clients)
- Pro Spieler: welche Figur er steuert. `IsMine()`, Tab und Tasten 1 bis 6 gelten heute für das eine eigene Squad.
- **Teamwechsel** nur zwischen Figuren des eigenen Squads, die die KI steuert. Eine Figur, die ein anderer Spieler hält, ist gesperrt.
- **Befehle** von der Taktikkarte als Server-RPC mit Prüfung (Berechtigung, Gültigkeit).
- **Squad-Zusammenstellung** im Briefing: Client meldet die Wahl dem Server.
- **Replizierter Zustand** im GameState und an den Figuren: Haltung, Verwundung, Waffe, Blickrichtung, Timer, Squad-Stand. HUD liest daraus.
- **Funkmeldungen** pro Seite oder Squad als Client-RPC.
- **Pause** entfällt im Mehrspielermodus.
- **Menü getrennt vom Match:** Server startet ohne Menü direkt mit `?Mission=`. Das Menü läuft nur lokal auf dem iPad.
- **NavMesh** im Server-Build, sonst bleibt die KI hängen.
- **Missionsdaten:** Server hat die Datei, Clients erhalten Lage, Squads und Briefing beim Beitritt.

### B. PvP-spezifisch
- **Sichtbarkeit pro Seite:** Karte und «zuletzt gesehen» werden auf dem Server pro Seite berechnet und nicht an die Gegenseite geschickt. Die Taktikkarte darf nur zeigen, was die eigene Seite gesehen hat.
- Replikation gegnerischer Figuren nach Relevanz prüfen (Wallhack-Risiko). Bei Freunden zweitrangig, aber früh festlegen.
- Fairness: gleiche Startbedingungen, Spiegelung der Startpunkte, Zeitlimit und Zone.
- Beide Seiten brauchen Sieg, Niederlage und Unentschieden aus Daten.

### C. Lobby und Verbinden
- Lobby-Zustand: Seite, Squad-Platz, Bereit, Host startet erst, wenn alle bereit sind.
- Lobby-Code löst zu Adresse und Port auf. Zuerst fester Server mit festem Code. Für mehrere Matches später ein kleiner Dienst.
- Versionsprüfung Client/Server (wichtig bei TestFlight-Updates).
- Beitritt mitten im Match, Verbindungsabbruch, Wiederverbinden. Verlassene Figur geht an die KI.
- Serverstatus im Hauptmenü (Mockup unten rechts).

### D. Server-Programm
- `OperationSakuraServer.Target.cs`. Voraussichtlich Source-Build-Engine nötig (zu prüfen).
- Linux-Build per Cross-Compile von Windows, Paket mit Mission, Karte, NavMesh.
- Betrieb: `systemd`-Dienst, UDP 7777 in Hostinger-Firewall und `ufw`, Logs, Neustart, Update-Skript.
- Mehrere Matches: mehrere Instanzen auf 7777 und höher.

### E. Messen
CPU und RAM auf dem Hostinger KVM 2 mit bis zu 40 Figuren, Bandbreite, Latenz über WLAN und Mobilfunk.

## Reihenfolge
1. Spiel im Editor mit Dedicated Server und zwei Clients durchspielen, Lücken bei der Replikation sammeln.
2. A und B umsetzen.
3. C (Lobby, Verbinden).
4. D (Linux-Server aufs Hostinger).
5. E (Messen), danach Feinschliff.

## Offen
- **Befehlsgewalt bei mehreren Spielern im selben Squad:** Vorschlag: Wer den Teamleiter-Platz hält, führt das Squad (Karte, Befehle an die KI). Die anderen Spieler steuern nur ihre eigene Figur. Zu entscheiden.
- Maximale Spielerzahl und Aufteilung (2 bis 4 insgesamt, z. B. 2 gegen 2).
- Regierungs-Figuren, -Waffen und -Animationen: Umfang für die erste spielbare Version.
- Wallhack-Schutz im PvP: wie streng?
