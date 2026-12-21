# Karte: ganze Karte und Zoom (Missionsplaner, Taktikkarte, Briefing) – Stand 22.11.2026

Wunsch von Christian (22.11.): In Missionsplaner und Karte die ganze Karte sehen und hineinzoomen können.

## Vorher

- Der Ausschnitt war immer quadratisch, seine Kante höchstens so lang wie die kürzere Kartenseite.
- Den Brückenkopf (4,5 × 2 km) sah man darum nie ganz, höchstens 2 × 2 km.
- Bewegen und Zoomen gab es nur mit Knöpfen im Planer (− + W O N S).

## Jetzt

- **Rechteckiger Ausschnitt** (`FSakuraMapView` in `SakuraMaps.h/.cpp`):
  - `Side` = Breite in cm, `Aspect` = Höhe/Breite der Zeichenfläche. Der Massstab ist in beide Richtungen gleich, alle U/V-Werte beziehen sich auf die gezeichnete Breite.
  - Ganz herausgezoomt passt die ganze Karte hinein, der Rand daneben bleibt dunkel (`ImageRect` zeigt, wo das Kartenbild liegt).
  - Zoom von ganzer Karte bis 300 m Breite.
  - Raster: 100 m nah, 500 m mittel, 1 km bei mehr als 6 km Breite.
- **Bedienung** (`FSakuraMapControl`, gleich in Planer und Taktikkarte):

| Eingabe | Wirkung |
|---|---|
| Mausrad / Trackpad-Zoom (Mac) | zoomen um den Mauszeiger |
| zwei Finger (iPad) | zoomen und verschieben |
| ziehen (linke Maustaste, ein Finger) | verschieben |
| rechte oder mittlere Maustaste ziehen | verschieben, setzt nie etwas |
| tippen / klicken (beim Loslassen, < 9 px Bewegung) | wie bisher: Start, Wegpunkt, Zone bzw. Figur wählen, Zielpunkt |

- **Planer:** öffnet mit der ganzen Karte. Unten die Knöpfe −, + und «Ganze Karte», oben ein Bedienhinweis. Klicks neben der Karte werden ignoriert.
- **Taktikkarte (Tablet):**
  - Öffnet wie bisher mit dem Ausschnitt rund um Mission und Squad.
  - Der Knopf «Ganze Karte» oben links schaltet auf die ganze Karte und wieder «Zurück».
  - Das Tablet ist breiter (1170 statt 1090), die Seitenleisten sind schmaler. Grösser geht nicht, weil das Design-Raster 1180 × 820 auch auf dem iPad (4:3) passen muss.
- **Briefing:** unverändert quadratisch, zeichnet aber korrekt, wenn der Ausschnitt über die Karte hinausgeht.

## Test-Optionen (Fotos)

- `?FotoUI=1`: Screenshot mit Oberfläche.
- `?FotoKarte=1`: Taktikkarte öffnen.
- `?FotoPlaner=1`: Planer öffnen. Er hält das Spiel an, darum laufen Foto und Beenden hier über den Kern-Ticker.
- `?FotoKartenZoom=f,u,v`: nach 1 s um den Punkt u/v zoomen (`ASakuraPlayerController::DebugMapZoom`).

## Getestet (Brückenkopf, Fotos `Saved/Fotos/k1…k5`)

- Taktikkarte mit dem Missionsausschnitt, mit der ganzen Karte (4500 m breit) und nah (350 m).
- Planer mit der ganzen Karte und nah (540 m).
- Das Kartenbild bleibt bis 300 m Breite gut lesbar.
- Nicht geprüft: Touch und Pinch auf dem iPad (nur Mac-Build).

Sicherung vor dem Umbau: `_sicherung/Source_2026-11-22_vor_Kartenzoom`.
