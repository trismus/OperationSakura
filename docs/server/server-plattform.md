# Server-Plattform: Homepage, Quellcode, Gameserver, Tracking (Entwurf v0.1, 22.11.2026)

Ein Docker-Compose-Stack für den Hostinger VPS (KVM 2). Ergänzt `server-umsetzung` (Abschnitt D, Betrieb) und `unreal-setup`. Die Datei `docker-compose.yml` und die Vorlage `.env.example` liegen bei Christian; sie sind nicht im Projekt gespeichert.

## Bestandteile
| Dienst | Aufgabe | Adresse |
|---|---|---|
| Caddy | Reverse Proxy, HTTPS automatisch (Let's Encrypt), liefert die Homepage aus `./site` | `https://<DOMAIN>` |
| Gitea | Quellcode, Git LFS, SSH auf Port 2222 | `https://git.<DOMAIN>` |
| Postgres 17 | Datenbank für Gitea und Tracking, tägliche Sicherung nach `./backups` | intern |
| Telemetrie-API | nimmt Ereignisse vom Gameserver entgegen (Schlüssel nötig) | nur intern |
| Grafana | Auswertung, Dashboard «Operation Sakura: Übersicht» | `https://stats.<DOMAIN>` |
| Gameserver | Unreal Dedicated Server für Linux, UDP 7777 | Profil `game`, startet erst mit `--profile game` |

Alle Konfigurationen (Caddy, Datenbank-Schema, Grafana, Telemetrie-Code) sind in der Compose-Datei eingebettet (`configs: content`, Compose ab 2.23.1).

## Geprüft und nicht geprüft
- Geprüft: Compose-Syntax (`docker compose config`, Variablen werden eingesetzt), Datenbank-Schema und alle Dashboard-Abfragen gegen Postgres 16 (im Betrieb 17), Telemetrie-API mit simuliertem Match (Spielzeit, Befehle, Spielweise, Heatmap, Nur-Lese-Benutzer für Grafana), Startzeile des Gameservers mit Platzhalter-Skript.
- Nicht geprüft: tatsächlicher Start der Container auf dem VPS, Caddy-Zertifikate, Gitea-Installation, Darstellung des Grafana-Dashboards, echter UE-Linux-Server. Der Docker-Daemon stand beim Bau nicht zur Verfügung.
- Gitea-Version: `GITEA_VERSION` in `.env` ist auf 1.24 gesetzt, weil die neueste Version nicht ermittelt werden konnte. Vor dem Start auf Docker Hub nachsehen.

## Inbetriebnahme (Reihenfolge)
1. VPS: `docker compose version` (mindestens 2.23.1), Ports 80 und 443 müssen frei sein (Hostinger-Vorlagen wie n8n oder Paperclip können sie belegen).
2. DNS: A-Records `@`, `git`, `stats` auf die VPS-IP.
3. Ordner anlegen, `docker-compose.yml` und `.env` hineinlegen. Passwörter mit `openssl rand -hex 24` erzeugen (nur Buchstaben und Ziffern).
4. Starten. Sofort `https://git.<DOMAIN>` öffnen: Installationsseite, Admin-Konto anlegen. Registrierung ist ausgeschaltet, Repos sind privat.
5. Grafana: Benutzer `admin`, Passwort aus `GRAFANA_ADMIN_PASSWORD`.
6. Firewall (Hostinger und `ufw`): 80, 443, 2222 TCP, 443 und 7777 UDP. Docker umgeht `ufw` bei veröffentlichten Ports, deshalb nur diese Ports veröffentlichen.
7. Gameserver: Linux-Build nach `./gameserver` kopieren, `chown -R 1000:1000 gameserver`, Startskript ausführbar machen, `GAME_BINARY` und `GAME_MAP` in `.env` setzen, dann `docker compose --profile game up -d`.
8. Backup: `./backups` (Datenbanken) reicht nicht allein. `./data/gitea` (Repos, LFS) zusätzlich auf eine externe Platte oder per Snapshot sichern und eine Wiederherstellung einmal üben.

## Tracking: Grundsätze
- Nur der Gameserver sendet Ereignisse (serverautoritativ, nicht manipulierbar), per HTTP an `http://telemetry:8080/v1/events` mit Kopfzeile `X-API-Key`. Die Umgebungsvariablen `TELEMETRY_URL` und `TELEMETRY_API_KEY` stehen im Gameserver-Container.
- Format: `{"events":[{"type","ts","match_id","player_id","payload":{...}}]}`, bis 500 Ereignisse pro Aufruf. `ts` ist optional (ISO 8601, sonst Serverzeit).
- `player_id` ist die Spieler-ID (pseudonym, zufällig, auf dem Gerät gespeichert), nicht der Klarname. Bei Ereignissen der KI-Figuren eines Spielers gilt die ID des Spielers, dem der Squad gehört. Gegner-KI: ohne `player_id`.
- Ungültige Ereignisse (z. B. `pos` ohne Zahlen) werden verworfen und in der Antwort als `rejected` gezählt.
- Datenschutz: nur pseudonyme IDs, keine Geräte- oder Standortdaten, die Mitspieler vorher informieren. Server in Deutschland.

## Ereigniskatalog (Entwurf)
| type | player_id | payload |
|---|---|---|
| `match_start` | nein | `scenario`, `mode` (solo/koop/pvp), `build`; `match_id` Pflicht |
| `match_end` | nein | `winner` (z. B. rebellen/regierung/unentschieden), `reason`; schliesst offene Sessions |
| `player_join` | ja | `name` (optional), `side` |
| `player_leave` | ja | |
| `command_issued` | ja | `command` (z. B. angreifen, sektor_scannen, halten, folgen), `role` des Befehlsempfängers, Zielpunkt `x`, `y` |
| `contact` | ja | erster Sichtkontakt: `distance_m`, `reporter_role` |
| `shot_fired` | ja | `weapon`, `role` |
| `hit` | ja | `weapon`, `distance_m`, `target_role` |
| `figure_down` | ja | `role`, `cause`, `wounded` (kampfunfähig) oder gefallen |
| `revive` | ja | Sanitäter bringt eine Figur zurück |
| `possession_switch` | ja | `from_role`, `to_role` |
| `posture_change` | ja | `posture` (stehen, knien, liegen) |
| `map_opened` / `map_closed` | ja | Zeit in der Taktikkarte |
| `phase_change` | nein | `phase` (planung, aufklaerung, kontakt) |
| `pos` | ja | `x`, `y`, `z` (UE-cm), `role`; alle 5 Sekunden pro eigener Figur |

Die Spezialbehandlung in der API: `match_start`, `match_end`, `player_join`, `player_leave` pflegen die Tabellen `matches` und `sessions` (Spielzeit). Alles andere landet nur in `events`.

## Auswertungen (Views in der Datenbank)
- `v_playtime`: Spielzeit und Matches pro Spieler.
- `v_match_summary`: Dauer, Spielerzahl, Sieger pro Match.
- `v_command_usage`: welche Befehle wie oft gebraucht werden.
- `v_strategy`: pro Spieler und Match Befehle, Teamwechsel, Schüsse, Treffer, Verluste, Zeit bis zum ersten Befehl und ersten Kontakt.
- `v_heatmap`: Aufenthaltsorte im 10-m-Raster (für eine spätere Kartendarstellung).

Fragen, die damit beantwortet werden: Wird die Planungsphase genutzt oder übersprungen? Welche Befehle bleiben ungenutzt? Wo fallen Entscheidungen (Heatmap, Verluste)? Gewinnt eine Seite zu oft (Balance)? Steigen Spieler vor Matchende aus (zu lang, zu schwer)? Daraus entstehen Szenario- und Balance-Änderungen.

## Offen
- Welche Domain und Subdomains?
- Ob der Gameserver in einem Container oder als `systemd`-Dienst läuft (Container ist hier vorbereitet). Mehrere Matches gleichzeitig: weitere Dienste mit Ports ab 7778.
- Ereigniskatalog mit dem Spielcode abgleichen, sobald die Replikation (Arbeitspaket A) steht.
- UE-Seite: kleiner HTTP-Sender im Server-Build (Warteschlange, Sammelversand alle paar Sekunden, Fehler dürfen das Spiel nie blockieren).
