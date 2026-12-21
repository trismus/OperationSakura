# Reusstal: Fahrzeug fährt unter dem Boden (verdeckte 2-m-Landscape) – Stand 01.12.2026, 11:00

Gehört zu `karte-reusstal.md` (Abschnitt «Gelände»).

## Symptom (Christian, iPad, 01.12. 10:40, Mission `heli_pinz`, Piranha)
- «Das Mesh-Netzwerk ist noch nicht konsistent»: Screenshot zeigt beige Flächen, die schräg wie Wände aufsteigen, Häuser ohne Sockel, der Piranha steht in einer «Mulde».
- iPad-Log (`_log/ipad_mesh_Sakura.log`): Bis (−38343 / 108657) fährt der Piranha 1,33 m über der 1-m-Kern-Landscape (richtig). Ab (−40130 / 106570) liegt er 1,36 m über der **2-m-Landscape**, also 2,6 m **unter** der sichtbaren Kern-Oberfläche. Er fährt danach unter dem Boden weiter. Die beigen «Wände» sind Strassenbänder und Sockel, von unten gesehen.

## Ursache
- Im Kern liegen zwei Landscapes übereinander: oben der 1-m-Kern, 4 m darunter die 2-m-Landscape. Beide hatten Kollision.
- An der Stelle steigt der Kern auf ca. 9 m um 6 m an (Böschung).
- `ASakuraVehicle::GroundAt` sucht den Boden mit einem Strahl von 1,3 m über der bisherigen Höhe bis 6 m darunter. An der Böschung beginnt der Strahl unter der Kern-Fläche. Eine Landscape-Kollision trifft man von unten nicht, also trifft der Strahl die 2-m-Landscape 4 m tiefer. Danach findet das Fahrzeug den Kern nie mehr (4 m > 1,3 m).
- Im Level sind die Daten richtig: `562_rt_mesh_diag.py` (Line-Trace an der Fahrspur) trifft zuerst den Kern, darunter die 2-m-Landscape. Die Strassenbänder (`strassen.npz`) weichen höchstens 0,5 m vom Kern ab.
- Figuren (Kapsel) und das NavMesh konnten ebenso auf die verdeckte Fläche geraten.

## Fix (01.12., 10:51)
- `USakuraStreaming::HideBuriedLandscape(UWorld*)` (`SakuraStreaming.h/.cpp`): Sucht die feinste Landscape (kleinste Skala), nimmt das Rechteck um ihre Komponenten. Bei allen gröberen Landscapes verlieren Komponenten, die ganz darin liegen, Kollision (`NoCollision`), Navigation (`SetCanEverAffectNavigation(false)`) und Sichtbarkeit. Karten mit einer Landscape: keine Wirkung. Log: `SAKURA GELAENDE: 720 verdeckte Landscape-Komponenten ohne Kollision, 720 unsichtbar`.
- Aufruf: `ASakuraGameMode::ResolveStarts` direkt nach `StreamPrepare()` (vor `SnapToGround` und Spawn) und `ASakuraPlayerController::BeginPlay` auf Mehrspieler-Clients (`!HasAuthority()`).
- Nebeneffekt: weniger Kollision und Draw-Calls auf dem iPad.
- Sicherung: `_sicherung/Source_2026-12-01_vor_Gelaende_verdeckt/`.

## Geprüft
- Mac-Build 10:51 ok (mit den ungebauten Touch-Änderungen der anderen Sitzung).
- `Gelaende/scripts/rt_test_boeschung.sh` + Mission `Saved/Missionen/rt_test_boeschung.json`: Piranha startet auf Christians Spur (−38343 / 108657, Blick 229), fährt mit Gas (`?FotoLauf=14`). Vorher iPad: 2,6 m unter dem Kern. Jetzt: über die Böschung hoch, 1,33 m über dem Kern, steht im Hof zwischen den Häusern (Foto `rt_boeschung_neu2`).

## Grenzen
- Mit World-Partition-Streaming (heute aus) müssten nachgeladene Proxies erneut behandelt werden (Aufruf nach dem Laden).
- `GroundAt` bleibt unverändert. Liegen einmal zwei Flächen mit Kollision übereinander (z. B. Brücke über Strasse), kann ein Fahrzeug an einer steilen Kante weiterhin auf die untere geraten.
