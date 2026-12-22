# Operation Sakura – Squad-Design v0.3

Erster Baustein des Spiels: **ein einzelnes 6er-Squad der Rebellen**, vom Spieler als Teamleiter geführt. Multiplayer-Prinzip (jeder eigenes Squad, Zusammenspiel über geteilte Karte statt Hierarchie) wird später geklärt.

Hinweis zur Grösse: Eine Infanteriegruppe der Schweizer Armee hat nach meinem Wissen etwa 8 bis 10 Soldaten (nicht verifiziert). Das 6er-Squad ist bewusst etwas kleiner (Trupp-Grösse) für KI, Befehle und Netzwerk.

## Mitglieder (Vorschlag)
1. **Teamleiter** – der Spieler.
2. **Schütze** – Standard-Sturmgewehr.
3. **MG-Schütze** – Unterstützungsfeuer.
4. **Scharfschütze** – Fernoptik, scannt Sektoren und meldet, Präzisionsfeuer.
5. **Sanitäter** – Erste Hilfe für Verwundete.
6. **Spezialist** – Rebellen: Molotow und Improvisiertes (Regierungsseite später: Panzerabwehr).

## Befehle, erste Version
- **Bewegen** zu einem Punkt auf der Karte
- **Halten** / Stellung beziehen
- **Sektor scannen und melden**
- **Deckung nehmen**
- **Angreifen** / **Feuer halten**

Später: Formationen (Linie, Kolonne, Keil), Rückzug, Folgen, Verhalten (ruhig, vorsichtig, kampfbereit), Feuerunterstützung, Fahrzeuge.

## Taktikkarte
- **Echtzeit**, keine Pause: Die Welt läuft weiter, während Befehle gegeben werden.
- Idee, damit es nicht hektisch wird: Karte als Gerät in der Spielwelt (Tablet/Funkgerät), der Spieler bleibt verwundbar. Klare, wenige Befehle, ruhige KI-Reaktionen.

## Verhalten der Squad-KI
- Sehen und Hören, Kontakte melden ("Kontakt, Nordost, 200 m").
- Deckung suchen, bei Beschuss unterdrückt reagieren.
- Verwundung statt HP-Balken, Sanitäter versorgt.
- Folgt Befehlen ruhig und nachvollziehbar, kein hektisches Verhalten.

## Teamwechsel
Der Spieler kann jederzeit in eines der fünf KI-Mitglieder wechseln. Das vorherige Mitglied wird wieder von der KI gesteuert.

## Aufbau-Reihenfolge in der Engine
1. Spielfigur mit Bewegung und einer Waffe.
2. KI-Figur, die einem Befehl folgt (Behavior Tree oder State Tree).
3. Befehlssystem als Daten (Befehl, Ziel, Verhalten).
4. Taktikkarte mit Positionieren und Befehlen (Echtzeit).
5. Teamwechsel (Steuerung zwischen Figuren tauschen).
6. Kontaktmeldungen, Deckung, Sanität.

## Offen
- Wie sieht die Taktikkarte im Spiel aus (Taschengerät, Overlay, Kartentisch)?
- Stellung halten oder Capture the Flag für die erste Operation?
