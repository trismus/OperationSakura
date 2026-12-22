# Voice Radio in Multiplayer (Sprachfunk, 2026-12-05)

Language: ASD-STE100 Simplified Technical English.

## 1. Decisions (Christian, 2026-12-05)

- The big solution: players speak to their team or to all connected players.
- Path: first our own server (no third party). If iPad or VPS fail, change to Epic Online Services Voice.
- Open microphone (no push-to-talk). Silence detection sends only speech.

## 2. Why not the built-in Unreal VOIP

`Engine/Source/Runtime/Online/Voice/Voice.Build.cs` (UE 5.8) has voice capture only for Windows, Mac, Linux and Android. There is no iOS capture. Thus the game uses its own pipeline:

| Step | Part | Note |
|---|---|---|
| Capture | Plugin `AudioCapture` (`Audio::FAudioCapture`) | iPad: device index 1 = VoiceProcessing IO with hardware echo cancellation (`bUseHardwareAEC`). Mac: default device (RtAudio). |
| Audio session (iPad) | `IOS/SakuraVoiceIOS.mm` | `EnableVoiceChat` (PlayAndRecord, speaker) and `BluetoothMicrophone`. The engine counts the features, so "off" returns to Playback. |
| Codec | `libOpus` (engine third party, IOS/Mac/Linux) | 16 kHz mono, 20 ms frames, 16 kbit/s, VOIP mode. |
| Transport | `USakuraVoiceComponent` on `ASakuraPlayerController` | Unreliable RPC `Server_Voice` (3 frames = 60 ms per RPC). The server sends `Client_Voice` to the recipients. |
| Filter | Server | Channel Team: only players with the same `PlayerTeam`. Channel Alle: all. Max 1200 bytes per RPC, max 40 RPC per second per player. The server does not decode or save audio. |
| Playback | `USoundWaveProcedural` per speaker | 2D (`bIsUISound`), 60 ms start buffer, Opus packet loss concealment, latency above 0.4 s is dropped. |

`OpenAudioCaptureStream` is not exported (no `UE_API`). The code uses the deprecated `OpenCaptureStream` with float data.

## 3. Files and changes

Backup: `_sicherung/2026-12-05_vor_Sprachfunk/`.

- New: `SakuraVoice.h`, `SakuraVoice.cpp`, `IOS/SakuraVoiceIOS.mm`.
- `Sakura.uproject`: plugin `AudioCapture` enabled.
- `OperationSakura.Build.cs`: not for target type Server: `AudioCaptureCore`, `AudioCapture`, `AudioMixer`, `libOpus`, `SAKURA_VOICE_CLIENT=1`. Server: `SAKURA_VOICE_CLIENT=0` (relay only).
- `SakuraPlayerController`: new constructor, component `Voice` ("Sprachfunk").
- `SakuraSettings.cpp`, tab Ton: "Sprachfunk" on/off, "Lautstärke Sprachfunk" (save-game keys `SprachfunkAn`, `SprachfunkLautstaerke`; channel `SprachfunkKanal`).
- `DefaultEngine.ini`: `NSMicrophoneUsageDescription` = "Für den Sprachfunk im Mehrspieler: Deine Stimme geht nur an die Mitspieler und wird nicht gespeichert."

Operation:
- HUD (own Slate overlay, Z 9, right side, top 226): button "FUNK: TEAM" (green) / "FUNK: ALLE" (amber) / "MIKRO AUS". Below: "● sendet", microphone problem, speakers ("◉ Name · an alle").
- Mac key L: Team → Alle → Aus.
- The microphone is open only in multiplayer and not in channel Aus (iPad shows the orange dot only then).
- Console: `sakura.voice.testton 1`, `sakura.voice.schwelle -45` (dBFS), `sakura.voice.log 1`, `sakura.voice.startkanal 0|1|2` (test, not saved), `sakura.voice.kanal team|alle|aus`.

## 4. Fault found and corrected: join options

`USakuraNet::UrlOption` read `Conn->URL`. The client options are in `Conn->RequestURL`. Thus `?Seite`, `?Platz`, `?Ausruestung`, `?Id` and `?Vorschlag` never arrived (log: "Wunsch Seite -1"). Correction: fallback to `RequestURL` with `UGameplayStatics::ParseOption`.

Unreal replaces `?Name=` with the device name ("Christians-MacBook-P", on iPad "iPad"). Correction: the lobby also sends `?Spielername=`; the server calls `ChangeName`.

## 5. Test on the Mac (2026-12-05, 10:53–10:57)

Script: `_tools/sprachfunk_test.sh` (start: `_tools/Sprachfunk_Test.command`). Dedicated server (`-server`, port 7790, Brückenkopf, k4_die_bruecke) and 3 clients. Anna sends a test tone, Bert and Carl listen (channel Aus).

| Round | Anna channel | Bert (Rebellen, same side) | Carl (Regierung) | Lost |
|---|---|---|---|---|
| 1 | Team | 926 frames | 0 frames | 0 |
| 2 | Alle | 1016 frames | 1085 frames | 0 |

- Names, IDs and side wishes arrive (Bert, Anna: side 0; Carl: side 1).
- In an earlier run Bert and Carl sent with the real Mac microphone: Mac capture works.
- Data: approx. 0.7 KB/s per speaker.
- Mac build `SAKURA_BUILD_RESULT: 0`, no warnings in the new files.

## 6. Open points

1. Not seen: the HUD of the voice radio (Christian used a full-screen app, the Finder window was on another Space). Script `_tools/sprachfunk_bild.sh` is ready.
2. Not tested on the iPad: microphone permission, VoiceProcessing IO, echo with the speaker, AirPods.
3. Linux server build with the new code is necessary (`Server_Voice`, `Client_Voice`, join options).
4. Website (privacy page with "Sprachfunk" and "Missions-Bibliothek", wiki "Mehrspieler") is built in the work folder but not uploaded: the upload needs a decision of Christian. **Upload the privacy page before the iPad build with voice goes to TestFlight.**
5. Later: mute single players, positional voice (near figures) as a third channel, radio sound filter.
