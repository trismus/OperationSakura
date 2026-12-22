# Ton, erste Stufe (21.11.2026)

Das Spiel war bisher stumm. Jetzt gibt es eine erste Tonschicht. **Alle Klänge sind rechnerisch erzeugte Platzhalter** (Rauschen, Sinus, Filter), keine Aufnahmen. Ich kann nicht hören: geprüft ist, dass die Klänge laden und das Spiel damit ohne Fehler läuft, nicht wie es klingt.

## iPad ohne Ton (01.12.2026, behoben, auf dem Gerät noch zu bestätigen)

- Meldung Christian: auf dem iPad kein Ton.
- Befund im iPad-Log: Die Klänge laden (keine Meldung «Klang fehlt»), der Audio-Mixer läuft. Aber Unreal öffnet die iOS-Audio-Sitzung als `AVAudioSessionCategoryAmbient`. Diese Kategorie ist stumm, sobald das iPad im Stumm-Modus ist.
- Lösung: `SakuraAudio::UsePlaybackSession()` stellt auf iOS die Sitzung auf «Playback» (`[[IOSAppDelegate GetDelegate] SetFeature:EAudioFeature::Playback Active:true]`). Aufruf in `ASakuraPlayerController::BeginPlay` (nur lokaler Controller). Über `SetFeature`, damit Unreal die Wahl auch nach einer Unterbrechung wieder setzt.
- Dateien: neu `SakuraAudioIOS.mm` (Objective-C++, nur iOS), leere Fassung für andere Plattformen am Ende von `SakuraAudio.cpp`, `OperationSakura.Build.cs` mit `ApplicationCore` für iOS.
- Folge: Das Spiel stoppt Musik anderer Apps (wie andere Spiele).
- Prüfen im iPad-Log: Zeile `SAKURA TON: Audio-Sitzung auf Playback gestellt` und `LogIOSAudioSession: … Category:AVAudioSessionCategoryPlayback`.
- iPad-Build 01.12.2026, 14:32. Sicherung: `_sicherung/Source_2026-12-01_vor_Ton_iPad`.

## Was zu hören sein sollte

| Was | Klang | Regel |
|---|---|---|
| Schuss | `S_Schuss_Gewehr`, `S_Schuss_MG`, `S_Schuss_Scharf` | je nach Rolle. Hörbar bis rund 1.8 km, in der Ferne dumpfer. **Schall braucht Zeit (343 m/s)**: ferne Schüsse hört man verzögert |
| Einschlag | `S_Einschlag` | am Treffpunkt, bis 70 m |
| Schritte | `S_Schritt_Gras_1…4` | alle Figuren, nach zurückgelegtem Weg. Stehen 80 cm je Schritt, Sprint lauter und weiter hörbar (45 m), Knien und Liegen leise (18 m, 12 m) |
| Schritte im Wasser | `S_Schritt_Wasser_1…2` | beim Waten |
| Umgebung Feld | `S_Amb_Feld` (Schleife 24 s) | Wind, Laub, ein paar Vogelrufe; läuft immer, auch im Menü |
| Umgebung Fluss | `S_Amb_Fluss` (Schleife 12 s) | wird lauter, je näher Wasser ist (0, 8, 20, 40 m) |
| Funk | `S_Funk` | bei jeder Funkmeldung in den Untertiteln |
| Knöpfe | `S_Klick` | alle Menüknöpfe |

## Code

- `SakuraAudio.h/.cpp`: `Sound(Name)` lädt `/Game/Sakura/Audio/<Name>`, `Falloff(Inner, Distance)` erzeugt die Abnahme mit der Entfernung im Code (keine Attenuation-Assets), `PlayAt(...)` mit optionaler Schallverzögerung, `Play2D(...)`, `UsePlaybackSession()` (iOS). Fehlt ein Klang, bleibt es still und im Log steht «SAKURA TON: Klang fehlt».
- `SakuraCharacter`: `Multicast_FireFx` (vom Server an alle, Knall und Einschlag), `UpdateFootsteps()` im Tick.
- `SakuraPlayerController`: Audio-Sitzung und Umgebungsschleifen in `BeginPlay`, `UpdateAmbience()` alle 0.3 s, Funkton in `AddRadio`.
- `SakuraStyle`: Klick als Druckton der Knöpfe.
- Sicherung vorher: `_sicherung/Source_2026-11-21_vor_Ton`.

## Klänge erzeugen und importieren

- `Gelaende/scripts/220_audio_erzeugen.py` (läuft in Python mit numpy) schreibt `Gelaende/export/audio/*.wav` (Mono, 44.1 kHz).
- `Gelaende/scripts/221_audio_import.py` importiert nach `/Game/Sakura/Audio` und stellt `S_Amb_*` auf Endlos. Geht ohne Fenster: `UnrealEditor-Cmd Sakura.uproject -run=pythonscript -script=<Pfad>`.
- Einen Klang ersetzen: WAV mit gleichem Namen in `export/audio` legen, Importskript laufen lassen. Der Code muss nicht geändert werden.

## Offen

- Abhören und abmischen (Lautstärken, Reichweiten). Die Werte stehen in `Multicast_FireFx_Implementation`, `UpdateFootsteps` und `UpdateAmbience`.
- Echte Aufnahmen statt Platzhalter (Lizenz beachten).
- Fehlt noch: Überschallknall und Pfeifen vorbeifliegender Geschosse, Treffer an der eigenen Figur, Nachladen, Stimmen und Funksprüche, Untergrund je Boden (Strasse, Wald), Hall in Gebäuden, Musik, Lautstärke-Einstellungen, Ton der Touch-Knöpfe.
