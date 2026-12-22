# Konzept: Kampagnen-Editor und hochwertige Missionen (Entwurf v0.1, 05.12.2026)

Wunsch von Christian (05.12.): Den Web-Planer massiv ausbauen, um ganze Kampagnen zu produzieren. Texte einblenden, nach einer Zeit neue Ziele vorgeben, Tag und Wetter einfach gestalten, leere Fahrzeuge ohne Squad platzieren. Vorlage: Operation Flashpoint (OFP).

Dieses Dokument ist ein Vorschlag. Gebaut ist davon nur, was in Abschnitt 2 steht.

---

## 1. Leitbild: Was OFP-Missionen gut machte

Lange OFP-Missionen wirken nicht wegen der Technik, sondern wegen sechs Dingen. Jedes davon braucht einen Baustein im Editor:

| Was der Spieler erlebt | Was der Missionsbauer dafür braucht |
|---|---|
| Er weiss vorher, worum es geht | Briefing mit Lage, Auftrag, Notizen und Karte mit Markern |
| Der Auftrag ändert sich unterwegs | Aufgabenliste mit Zuständen, neue Ziele per Auslöser |
| Die Welt reagiert auf ihn | Auslöser, Wegpunkt-Typen, Synchronisierung («warte, bis …») |
| Es gibt ruhige Phasen und Höhepunkte | Zeitverlauf, Wetterwechsel, Funk, Texteinblendungen, Musik |
| Er hat Mittel und Auswege | leere Fahrzeuge, Munitionskisten, mehrere Wege zum Ziel |
| Sein Erfolg zählt weiter | Kampagne mit Verzweigung, Verluste und Material werden übernommen |

---

## 2. Stand heute

**Das Spiel kann:** Squads mit Rollen und Ausrüstung, Fahrzeuge je Squad (Eagle, Piranha, Pinzgauer, Leopard, Blackhawk, Little Bird, Boot), Routen mit Wartezeit, Verhalten angreifen / halten / passiv, Erscheinen nach Zeit, Zone oder Auslöser, vier Zieltypen (ausschalten, Zone halten, Zone nehmen, entkommen), CTF, vier Tageszeiten, drei Wetter, Auslöser v1 (Gebiet, Zeit, Squad gefallen, Merker → Squad erscheint, Funk, Merker, Sieg, mehr Zeit), Mehrspieler mit Sprachfunk, Missions-Bibliothek mit Teilen-Code.

**Leere Fahrzeuge gibt es im Spiel schon** (Feld `geparkt`: Typ, Ort, Blick, Seite). Sie fehlen nur im Web-Planer.

**Die Kampagne** ist heute eine feste Liste von Missionen: gewonnen schaltet die nächste frei. Keine Zwischentexte, keine Verzweigung, keine Übernahme.

**Der Web-Planer** (online) baut eine einzelne Mission: Karte, Squads, Routen, Gebiete, Auslöser.

---

## 3. Bausteine

Markierung: **[neu im Spiel]** braucht Spielcode und einen neuen Build. **[nur Editor]** geht sofort im Web-Planer.

### A. Kampagne

OFP: Missionen in fester Folge mit Verzweigung je nach Ende («end1» bis «end6»), Zwischensequenzen, Waffen und Überlebende werden mitgenommen.

- **Kampagnen-Datei** mit Titel, Beschreibung, Titelbild, Kapiteln und Missionen. **[neu im Spiel]**
- **Verzweigung:** Jede Mission hat benannte Enden (z. B. «Brücke gehalten», «Rückzug»). Pro Ende: welche Mission folgt. Eine Niederlage kann die Geschichte weiterführen, statt nur «nochmals».
- **Zwischentexte:** Text vor und nach jeder Mission (Tagebuch, Funkprotokoll, Lagebericht), mit Bild.
- **Übernahme:** Gefallene bleiben gefallen (wahlweise), verbrauchte Munition und erbeutete Waffen bleiben, Kampagnen-Merker gelten über Missionen hinweg («Brücke gesprengt» in Mission 2 ändert Mission 4).
- **Fortschritt pro Gruppe** auf dem Server mit Kampagnen-Code (entschieden am 05.12.).
- **Koop und PvP:** Pro Mission festlegen, welche Squads Spieler übernehmen dürfen, auf beiden Seiten.

### B. Briefing und Abschluss

OFP: Briefing mit Plan, Notizen, Aufgabenliste und Karte mit Markern. Debriefing je nach Ende.

- **Briefing in Abschnitten:** Lage, Auftrag, Durchführung, Notizen. Pro Seite getrennt (PvP). **[neu im Spiel]**
- **Kartenmarker:** Punkt, Pfeil, Linie, Fläche, Text. Sichtbar im Briefing und auf der Taktikkarte, pro Seite. Marker lassen sich per Auslöser ein- und ausblenden.
- **Abschlusstext je Ende** und eine Auswertung (Ziele erfüllt, Verluste, Zeit).

### C. Ziele (Aufgabenliste)

Das ist der Kern für «nach einer Zeit neue Zielvorgaben». **[neu im Spiel]**

- Eine Mission hat **beliebig viele Aufgaben** statt eines einzigen Ziels. Jede Aufgabe hat Titel, Beschreibung, Seite, Marker und einen Zustand: versteckt, offen, erfüllt, gescheitert.
- Auslöser ändern den Zustand. Beispiel: Nach 10 Minuten wird «Brücke halten» erfüllt und «Zieht euch nach Rottenschwil zurück» erscheint.
- **Haupt- und Nebenaufgaben:** Nebenaufgaben sind freiwillig und zählen für die Auswertung oder die Kampagne.
- **Fertige Aufgabentypen**, die sich selbst prüfen, damit man nicht alles von Hand verdrahten muss:

| Typ | Erfüllt, wenn |
|---|---|
| Gebiet erreichen | Spieler oder Squad ist im Gebiet |
| Gebiet halten | eigene Seite allein im Gebiet für X Sekunden |
| Gebiet räumen | kein Gegner mehr im Gebiet |
| Squad ausschalten | alle Mitglieder gefallen |
| Zielperson ausschalten | bestimmte Figur gefallen |
| Fahrzeug zerstören oder erobern | Zustand 0 bzw. eigener Fahrer |
| Beschützen | Figur, Squad oder Fahrzeug lebt bis zu einem Ereignis |
| Eskortieren | Fahrzeug erreicht ein Gebiet |
| Überleben | Zeit abgelaufen, Squad lebt |
| Frei | nur per Auslöser |

### D. Texte, Funk und Ton

OFP: `titleText`, `cutText`, `hint`, Funksprüche mit Sprecher, Musik.

- **Einblendung gross** (Mitte, mit Ein- und Ausblenden): Kapitel, Ort und Uhrzeit («Reusstal, 05:40»). **[neu im Spiel]**
- **Untertitel** unten: erzählender Text, mehrere Zeilen nacheinander.
- **Hinweis** oben rechts: Spielhilfe («Halte L für Funk»).
- **Funk mit Sprecher:** Name des Sprechers und Text, wahlweise nur an ein Squad. Gibt es als Aktion schon, neu sind Sprecher und Empfänger.
- **Gespräch:** mehrere Funkzeilen mit Abständen als eine Aktion, damit man nicht fünf Auslöser bauen muss.
- **Ton und Musik:** Stück aus einer festen Liste starten oder stoppen, Geräusch an einem Ort (Explosion, Sirene).
- **Schwarzblende** mit Text für Anfang, Ende und Zeitsprung.

### E. Tag, Wetter, Stimmung

OFP: Uhrzeit, Datum, Wetter jetzt und Prognose, Nebel jetzt und Prognose. Das Wetter wandert während der Mission.

- **Uhrzeit stufenlos** (Schieber 00:00–24:00) statt vier Stufen. Sonne und Mond folgen der Uhrzeit. **[neu im Spiel]**
- **Zeitverlauf:** Faktor 0 (steht), 1 (echt) bis 60. Eine lange Mission kann vom Nachmittag in die Nacht laufen.
- **Wetter mit Reglern:** Bewölkung, Nebel als Sichtweite in Metern, Regen, Wind. Dazu fertige Stimmungen als Knopf («Morgennebel», «Gewitterabend», «Klare Nacht»).
- **Verlauf:** Start- und Endwetter mit Dauer, oder Wechsel per Auslöser («wenn die Brücke fällt, zieht Nebel auf, in 3 Minuten»).
- **KI sieht so weit wie der Spieler:** Nebel und Nacht begrenzen die Sicht der KI. Sonst ist Nebel unfair.
- **Vorschau im Editor:** Farbstreifen des Himmels und Sonnenstand auf der Karte.

### F. Squads und Figuren

- **Können** (Rekrut bis Elite), **Feuerregel** (nicht schiessen, nur zurückschiessen, frei), **Haltung**, **Formation**, **Tempo**. Als Start und je Wegpunkt. **[neu im Spiel]**
- **Eigene Namen** und **Zielperson** je Figur. Offiziers-Figur.
- **Zustand beim Start:** Munition in Prozent, verwundet, im Fahrzeug eines anderen Squads.
- **Zufall wie in OFP:** Wahrscheinlichkeit, dass ein Squad überhaupt da ist, und Streuradius für den Start. Macht eine Mission beim zweiten Spielen anders.
- **Ausrüstung je Figur** im Editor (das Spiel kann es, der Planer nicht). **[nur Editor]**

### G. Fahrzeuge

- **Leere Fahrzeuge** im Editor platzieren: Typ, Ort, Blick. **[nur Editor]**, das Spiel kann es.
- Neu dazu: **neutral** (keiner Seite zugeordnet), **abgeschlossen**, **Zustand und Treibstoff** beim Start, **Name** (für Aufgaben und Auslöser). **[neu im Spiel]**
- Fahrzeug als Aufgabe (zerstören, erobern, heil ans Ziel bringen) und als Bedingung («Spieler sitzt im Eagle»).

### H. Objekte

- **Munitions- und Sanitätskisten** mit Inhalt. **[neu im Spiel]**
- **Kulisse:** Strassensperre, Sandsäcke, Zelt, Feuer, Lampe, Wrack, Gefallene. Aus einer festen Liste.
- **Sprengziel** (Brücke, Funkmast, Lager) als Aufgabe.

### I. Wegpunkte mit Typ

OFP-Wegpunkte hatten einen Typ. Heute kennt das Spiel nur «gehe dorthin» und «halten».

| Typ | Bedeutung |
|---|---|
| Gehen | wie heute |
| Suchen und zerstören | Gebiet durchkämmen |
| Bewachen | Punkt halten, bei Kontakt in der Nähe eingreifen |
| Einsteigen | in ein bestimmtes Fahrzeug |
| Absetzen | Passagiere aussteigen lassen, selbst weiter |
| Aussteigen | alle raus, zu Fuss weiter |
| Patrouille | zurück zum ersten Wegpunkt (Schleife) |
| Folgen | einem Squad oder Fahrzeug folgen (Eskorte) |
| Warten | bis ein Auslöser kommt |

Je Wegpunkt: Tempo, Formation, Feuerregel, Wartezeit. «Warten, bis Auslöser X» ist die Synchronisierung aus OFP: Der Hinterhalt eröffnet erst, wenn die Kolonne im Gebiet steht. **[neu im Spiel]**

### J. Auslöser, zweite Stufe

**Neue Bedingungen:** Aufgabe hat Zustand, Fahrzeug zerstört oder besetzt, Figur gefallen, Seite hat höchstens X Kampffähige, Uhrzeit der Spielwelt, Spieler sieht Gebiet, Funk-Befehl des Spielers (OFP «Radio Alpha»: der Spieler löst selbst etwas aus, z. B. «Verstärkung anfordern»), Zufall (X %), Kampagnen-Merker, Zahl der Spieler.

**Neue Aktionen:** Aufgabe setzen, Text einblenden, Gespräch, Marker zeigen, Wetter und Uhrzeit ändern, Squad auf neue Route schicken, Verhalten und Feuerregel eines Squads ändern, Squad entfernen, Fahrzeug aufschliessen, Ton und Musik, Explosion, Speicherpunkt, Mission mit benanntem Ende beenden, Kampagnen-Merker setzen.

**Ablauf:** Zufällige Verzögerung (min / max wie in OFP), «Sonst»-Zweig, Auslöser gegenseitig ein- und ausschalten, Ordner für Übersicht. **[neu im Spiel]**

### K. Mehrspieler

- **Spielbare Plätze** pro Squad und Seite, statt genau eines Spieler-Squads.
- **Wiedereinstieg** einstellbar: keiner, in Wellen, als nächste KI-Figur.
- **Stärke nach Spielerzahl:** Squads nur ab X Spielern, damit eine Mission zu zweit und zu viert passt.
- **Späterer Beitritt:** Wer nachkommt, sieht den aktuellen Stand der Aufgaben und Marker.

### L. Lange Missionen

- **Speicherpunkte** per Auslöser (Einzelspieler), im Mehrspieler Wiedereinstieg an einem neuen Ort.
- **Zeitlimit abschaltbar**, Phasen statt einer Uhr.

---

## 4. Der Editor (Webseite)

**Zwei Ebenen**

1. **Kampagne:** Fluss-Ansicht. Missionen als Kästen, Enden als Pfeile zur nächsten Mission. Zwischentexte an den Pfeilen. Kampagnen-Merker als Liste.
2. **Mission:** wie heute, mit mehr Reitern: Lage, Umgebung, Einheiten, Fahrzeuge und Objekte, Marker, Aufgaben, Auslöser, Texte, Mehrspieler, Prüfen.

**Was die Arbeit schnell macht**

- **Ebenen auf der Karte** ein- und ausblenden (Rebellen, Regierung, Gebiete, Marker, Fahrzeuge).
- **Zeitleiste:** Alle Auslöser mit Zeitbedingung auf einer Achse, dazu Wetter und Tageslicht. Man sieht den Ablauf der Mission auf einen Blick.
- **Verknüpfungen sichtbar:** Linie vom Gebiet zum Squad, das dadurch erscheint.
- **Bausteine:** Fertige Gruppen zum Einsetzen («Strassensperre mit 4 Mann», «Panzer-Hinterhalt», «Helikopter setzt Squad ab»), eigene Bausteine speichern.
- **Kopieren, Rückgängig, Mehrfachauswahl, Suchen.**
- **Probelauf im Browser:** Der Editor spielt die Auslöser ohne Spiel durch («Spieler betritt Gebiet A bei Minute 3») und zeigt, was wann passiert. Findet Fehler in der Logik, bevor man das iPad in die Hand nimmt.
- **Prüfung mit Hinweisen:** Start im Wasser, Squad ohne Weg zum Ziel, Aufgabe ohne Auslöser, Auslöser, der nie kommen kann, zu viele Figuren fürs iPad.

**Speichern und Besitz**

- **Entwurf und veröffentlicht** getrennt. Ein Entwurf liegt auf dem Server, ist aber nicht in der Bibliothek.
- **Bearbeiten-Schlüssel** pro Kampagne: Wer ihn hat, darf ändern. Der Teilen-Code bleibt beim Ändern gleich. Heute bekommt jede Änderung einen neuen Code, das geht für eine Kampagne nicht.
- **Versionen:** Die letzten Stände bleiben, ein Stand lässt sich zurückholen.
- **Direkt testen:** Knopf «Auf dem Server starten» lädt den Entwurf auf den Spielserver.

---

## 5. Format und Server

- **Missionsformat 2** mit den neuen Feldern. Format 1 bleibt lesbar. Der Editor wandelt alte Missionen um.
- **App-Version prüfen:** Eine Mission nennt die Bausteine, die sie braucht. Eine ältere App lehnt sie mit einem klaren Text ab, statt Auslöser still zu übergehen.
- **Server:** Tabellen für Kampagnen, Entwürfe, Versionen und Gruppen-Fortschritt. Bilder für Zwischentexte mit Grössenlimit.
- **Grenzen fürs iPad:** Figuren, Fahrzeuge, Objekte und gleichzeitig aktive Squads begrenzt. Der Editor zeigt die Auslastung als Balken.

---

## 6. Etappen

Jede Etappe ist für sich brauchbar. Aufwand: klein = Stunden, mittel = ein bis zwei Tage, gross = mehr.

| # | Etappe | Inhalt | Aufwand | Danach kannst du |
|---|---|---|---|---|
| 1 | **Deine vier Wünsche** | Leere Fahrzeuge im Editor. Texteinblendung (gross, Untertitel, Hinweis). Aufgabenliste mit «neue Aufgabe per Auslöser». Uhrzeit stufenlos, Nebel-Sichtweite, Wetterwechsel per Auslöser. | mittel | eine Mission mit Wendungen und Stimmung bauen |
| 2 | **Kampagne** | Kampagnen-Datei, Enden und Verzweigung, Zwischentexte, Fortschritt pro Gruppe, Entwurf und Bearbeiten-Schlüssel, Kampagnen-Ansicht im Editor | gross | eine Kampagne von A bis Z im Browser bauen und mit Freunden spielen |
| 3 | **Lebendige Gegner** | Wegpunkt-Typen, «warten bis Auslöser», Feuerregel, Können, Squad auf neue Route, Fahrzeug-Zustände | gross | Hinterhalte, Patrouillen, Eskorten, Absetzen per Helikopter |
| 4 | **Briefing und Karte** | Briefing in Abschnitten, Kartenmarker, Abschluss je Ende, Aufgabentypen komplett | mittel | Missionen, die sich wie OFP lesen |
| 5 | **Editor-Komfort** | Zeitleiste, Probelauf, Bausteine, Rückgängig, Ebenen, Versionen | mittel | schnell und sicher bauen |
| 6 | **Feinschliff** | Objekte und Kisten, Musik und Ton, Zufall, Funk-Befehle des Spielers, Speicherpunkte, Übernahme von Verlusten | gross | Wiederspielwert und lange Missionen |

Die Etappen 1 und 3 brauchen jeweils einen neuen Build für iPad und Server. Deshalb lohnt es sich, Spielcode-Änderungen zu bündeln.

---

## 7. Offene Entscheide (Christian)

1. Reihenfolge so, oder zuerst die Kampagne (Etappe 2) und dann die Wünsche (Etappe 1)?
2. Kampagne mit Verzweigung, oder reicht eine gerade Folge mit Zwischentexten?
3. Übernahme von Verlusten in die nächste Mission: ja, nein oder wählbar pro Kampagne?
4. Soll der Editor offen für alle Spieler sein (wie heute) oder nur mit Schlüssel?
5. Musik und Ton: gibt es Stücke, oder zuerst ohne?
6. Mehrspieler: Reicht «Koop gegen KI» für die erste Kampagne, PvP später?
