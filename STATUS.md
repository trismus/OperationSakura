# Operation Sakura – Status

Purpose: This document gives the current state of the project. Read it first in each work session.

Last change: 2026-12-21. Current release: 0.2.11.

NOTE: Write all technical documents in English to ASD-STE100. The README is in German, because it is the entry point for the players.

## 1. What runs now

| Part | Version | State |
|---|---|---|
| Game server on the VPS | 0.2.11 | Online. Default mission `ctf_reusstal` |
| Homepage and API | 0.2.11 | Online. All pages give HTTP 200 |
| iPad build | 1.0 (58902052.0.71) | On TestFlight. The release to the group "Freunde" is open |
| Web mission planner | v2 | Online at `zentralesakura.systems/planer` |
| Admin area | 0.2.11 | Online at `/admin/`. Roles, server module and log are available |

Maps in the game: Geisshöfe, Brückenkopf, Reusstal, Dunkler Wald.
Campaigns: "Nebel über der Reuss" (act 1) and the campaign on the map Dunkler Wald (6 missions).

## 2. Open steps for release 0.2.11

1. Sign in to App Store Connect.
2. Open TestFlight and select build .71.
3. Write the test note in the field "Was soll getestet werden?". Then click "Sichern".
4. Add the group "Freunde". Then click "Weiter" and "Zur Prüfung übermitteln".

NOTE: Testers with build .70 cannot join the 0.2.11 server. They must install build .71.

## 3. Work in progress

| Topic | State | Document |
|---|---|---|
| Mission planner v3, release 0.3.0 | Packages 1, 2, 3, 6 and 7 are built and examined (format, markers and waypoints in the game, film player, marker step and film editor in the web planner). Packages 4, 5 and 8 are open. The planner page on the VPS does not have the steps "Marker" and "Filme" yet. | `docs/planer/konzept-planer-v3.md` |
| Campaign in the game | Planned as release 0.3.1, after 0.3.0 | `docs/planer/konzept-planer-v3.md` |
| Maps from the server | Data-card format. This is a separate and later task | `docs/planer/konzept-planer-v3.md` |
| Repository for documentation | This repository. All 153 project documents are mirrored to `docs/` (2026-12-22). | `docs/arbeitsweise-repo.md` |

## 4. Main gaps against the manifest

The full list is in section 35 of `docs/gameplay-manifest.md`. The most important gaps:

| Topic | Gap |
|---|---|
| Perception | The AI sees as far in fog and at night as in daylight. This breaks the fairness rule |
| Multiplayer | No test with two clients and two accounts in one match |
| Campaign | The campaign system in the game (list, unlock, progress) is not built |
| Save and load | Save and load during a mission is not built |
| Orders | Waypoints have no speed, posture and fire rule. Allied AI squads take no orders |
| Characters | The characters are not at the target quality |
| Audio | All sounds are synthetic placeholders. There are no voices |
| Weather | The time of day does not change during a mission. Rain, wind and snow are missing |

## 5. Known risks

- The disk of the VPS was 89 % full in December 2026. The Unreal engine uses 58 GB. Examine the free space before each server build.
- The licence for the Fern Lake plants on the maps Reusstal and Dunkler Wald is not clarified.
- Claude cannot hear. Christian must examine all new sounds.
- Claude cannot type passwords. Christian must sign in to Xcode and App Store Connect.

## 6. How to keep this document correct

1. Change this document when a release goes out or when a decision changes the plan.
2. Give the version, the date and the state of each part.
3. Move the details to the document of the topic. Keep this document short.
