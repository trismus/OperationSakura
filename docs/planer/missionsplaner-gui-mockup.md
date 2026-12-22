# Missionsplaner: GUI-Mockup (Entwurf v0.1, 20.11.2026)

Ergänzt `ipad-steuerung-und-gui` (Boards 14 und 15 im Design-Canvas «Operation Sakura – iPad Steuerung und GUI») und gehört zu `missionsplaner`, `missionsplaner-umsetzung`, `missionsplaner-stufe-2-ziele`, `applikation-menue-briefing-squads`. Christian wünschte das Mockup am 20.11. abends. Nichts davon ist im Code. Aktuell ist der Planer reines Slate mit Standard-Knöpfen und Luftbild, das Mockup ist das Zieldesign.

## Board 14: Hauptansicht (1180 × 820 pt)
- **Obere Leiste (64 pt):** Zurück, Missionsname (antippen = bearbeiten), Prüfstatus (grün «in Ordnung» oder Zahl der Fehler), Speichern, Testen ▶ (hervorgehoben).
- **Werkzeuge links (88 pt breit, Tasten 64 pt):** Wählen, Squad, Route (Wegpunkte), Zone, Ziel, Regeln, Briefing, Auslöser (gestrichelt, erst Stufe 3).
- **Karte:** Vollbild in der Mitte, derselbe Landeskartenstil wie Taktikkarte und Briefing. Zonen als Amber-Kreis mit Namensschild, Start der Rebellen als Sakura-Blüte, Start der Regierung als Sechseck «F», Route mit nummerierten Wegpunkten, gewählter Punkt in Magenta mit Kurzinfo («Warten · 20 s»). Hinweiszeile oben (was das Werkzeug beim Tippen tut), Zoom und Norden rechts, Squad-Leiste unten links mit «+ Squad».
- **Eigenschaften rechts (340 pt):** wechseln mit dem Werkzeug. Beim Wegpunkt: Auftrag (Queren, Warten, In Stellung, Angreifen), Wartezeit, Tempo (Gehen, Laufen, Sprint), Haltung, Feuerregel, Punkt löschen, Alle löschen.
- Bedienung: Werkzeug wählen, Karte antippen setzt, Ziehen verschiebt, Antippen eines Punktes öffnet die Eigenschaften, zwei Finger zoomen und verschieben.

## Board 15: Eigenschaften und Prüfung
- **A Squad:** Name, Seite (Rebellen, Regierung), Spieler oder KI, Mitgliederliste mit Rolle (Tipp wechselt die Rolle, Minus entfernt), «+ Mitglied», Blickrichtung am Start. KI-Squads zusätzlich Verhalten (greift an, hält Stellung). Bis 8 Squads und 40 Figuren je Mission.
- **B Ziel und Zone:** drei Missionsarten (Gegner ausschalten, Rebellen halten die Zone, Rebellen nehmen die Zone ein), Zonenname, Radius 10 bis 300 m, Einnahmedauer 5 bis 600 s.
- **C Regeln und Briefing:** Planung, Zeitlimit, Tageszeit, KI-Stärke; Briefing-Felder Lage, Auftrag, Zeit, Erwartet (je höchstens 400 Zeichen, Bildschirmtastatur).
- **D Auslöser (Vorschau Stufe 3):** Wenn-dann-Karten, Bedingungen (Zeit, Zone betreten, Verluste, Ziel erfüllt), Aktionen (Squad losschicken, Verstärkung, Funkmeldung, Mission beenden).
- **Prüfung vor Speichern und Testen:** Name, Start nicht im Wasser, Startpunkte mindestens 50 m auseinander, jede Seite hat ein Ziel und die Mission ist beendbar, Zonenziel hat eine Zone und der Angreifer startet ausserhalb. Bei Fehlern: Tippen auf die Prüfzeile springt zum ersten Fehler, roter Ring und Text an der Stelle. Speichern bleibt möglich, Testen ist gesperrt.

## Was das Mockup über den heutigen Stand hinaus zeigt
Wegpunkt-Auftrag, Wartezeit, Tempo, Haltung, Feuerregel (Stufe 2, nächster Schritt), mehrere Squads je Seite, Punkte ziehen, Zoom, Blickrichtung, Briefing-Felder und Auslöser (Stufe 3 und 4). Die Platzhalter (Texte, Zahlen) im Mockup sind keine Entscheide.

## Offen
1. Briefing im Planer: eigenes Panel (wie im Mockup) oder eigener Bildschirm?
2. Karte zoomen und verschieben: Zwei-Finger-Geste genügt, oder braucht es feste Knöpfe (im Mockup beides)?
3. Werkzeug «Wählen» und «Squad» getrennt halten, oder Squad automatisch beim Antippen des Startpunkts?
4. Missionsliste (spielen, bearbeiten, umbenennen, löschen) ist der Bildschirm «Missionen» aus dem Hauptmenü, noch nicht als Mockup gezeichnet.
5. Rückgängig und Wiederholen fehlen im Mockup (sinnvoll für Touch).
6. Rendering unverifiziert: Die Boards wurden geschrieben, aber nicht angeschaut.
