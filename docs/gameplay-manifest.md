# OPERATION SAKURA
## Gameplay Master Manifest – Version 1.4
### Squad-Based Tactical Military Sandbox

**Genre:** Tactical Military Sandbox / Squad-Based Action Simulation
**Game Modes:** Single player, cooperative and PvP multiplayer (2 to 4 players) from the start
**Engine:** Unreal Engine 5 (mobile renderer for iPad)
**Platform:** iPad (reference device iPad Air 5th generation), development on MacBook Pro
**Gameplay Reference:** Operation Flashpoint: Cold War Crisis, ArmA, Ghost Recon, Hidden & Dangerous 2, PUBG Mobile (gun feel, controls, open space)
**Status:** Binding guide for all work on the game. Date: 2026-12-21.

---

## 0. How to Use This Manifest

This manifest is the guiding document of Operation Sakura. Every feature, mission, asset, script and code change must agree with it.

Rules:

1. Before a change: check the change against this manifest (checklist in section 36).
2. If a change does not agree with the manifest, say so before the work starts.
3. A new explicit decision by Christian has priority over this manifest. After such a decision, update the manifest.
4. Detailed designs stay in the project documents (`claude/*.md`). This manifest contains the principles and the binding decisions. Section references in brackets point to the detailed documents.

### Changes from Version 1.3 (2026-12-21, 02:15)

- Added the server module of the administration (`/admin/`, admins only): load a mission now (also on another map), restart, default mission, mode after the match, server name, maximum players, kick and ban, message, restart of the game server process (sections 27, 28).
- After a match, the mode is set in the server module: vote, default mission, or the same mission again. The vote stays the default (section 27).
- When all players leave, the server goes back to the default mission (section 27).
- Admin rights in the game ("Zentrale") are built and tested on the Mac. Release 0.2.11 is open (section 27).

### Changes from Version 1.2 (2026-12-21)

- Added user roles: player, moderator, admin. Staff sign in with their account. Each staff action goes into a log (section 28).
- Added admin rights in the game on the running server: kick and ban, change or restart the mission, message to all players (section 27). Not built yet.
- Multiplayer needs an account since release 0.2.10 (section 27).
- Changed the mission library: uploads are public at once. Reports by players hide a mission. This replaces the approval rule of 2026-12-01 (decision of 2026-12-05, section 11).

### Changes from Version 1.1 (2026-12-01)

- Added the mission library on the server. Every player can upload a mission. A mission becomes public only after Christian approves it (section 11).
- After each match on the dedicated server, the players vote for the next mission. This replaces "the host selects the mission" (section 27).
- In multiplayer the pause menu does not stop the game (section 20).
- Removed Gitea from the server installation (section 28).
- Updated the gaps: the multiplayer module is installed and the Mac build is OK. The Linux server build and the test with 2 clients are open (section 35).

### Changes from Version 1.0

- Integrated the decisions and ideas from the project documents (setting, platform, maps, mission planner, campaign, weapons, vehicles, GUI, server, telemetry).
- Squad roles now agree with the roles in the game (section 5).
- Multiplayer is part of the game from the start, not a later expansion (section 27).
- The tactical map runs in real time. There is no tactical pause (section 20).
- New sections: Setting (3), Platform (4), Mission Planner (11), Weapons (14), World and Maps (22), Audio (23), Campaign (25), Server and Telemetry (28), Visual Quality (30), Development Principles (31), Open Decisions (34), Current Gaps (35), Checklist (36).

---

## 1. Core Gameplay Vision

Operation Sakura is a squad-based tactical military sandbox featuring open-ended mission design, direct character control, real-time squad command, seamless character switching and emergent gameplay within a persistent mission environment.

The player assumes operational control of a military squad. The standard squad has six members. A mission can define a smaller squad (for example the two-man sniper team of the campaign). Each squad member is an independent character with individual capabilities, equipment, responsibilities, physical conditions and limitations.

The player is not restricted to a single protagonist. Instead, the entire squad represents the playable entity.

At any moment during a mission, the player can assume direct control of any squad member while the remaining characters continue to operate autonomously under artificial intelligence or previously assigned orders.

The gameplay prioritizes tactical decision-making, situational awareness, coordination, resource management and adaptability over fast-paced arcade combat.

The game is a mix of strategy and shooter. The pace is calm, not hectic. Planning happens on the map. Shooter moments are deliberate.

The objective is to create a believable, systemic military environment rather than a sequence of predetermined cinematic encounters.

## 2. Gameplay Design Philosophy

The game must be built around the following fundamental principles:

- Player agency
- Tactical freedom
- Direct character control
- Real-time squad management
- Systemic gameplay
- Environmental interaction
- Persistent consequences
- Emergent situations
- Character specialization
- Situational awareness

The game defines the objectives, available resources and operational constraints. The player determines how to accomplish the mission.

There must not be a single predefined solution to a mission.

Success should result from understanding the environment, coordinating squad members and adapting to changing circumstances.

The game must avoid excessive scripting, artificial restrictions, invisible barriers and forced action sequences whenever possible.

### Design Pillars

1. **Vulnerability:** A few hits decide. No hero fantasy.
2. **Space and orientation:** Map, compass, reading the terrain.
3. **Comradeship:** Squad orders matter. Losses have weight.
4. **Beauty of decay:** A familiar landscape, marked by collapse.
5. **Calm and control:** Tactics before hectic action. "Who runs, does not fight."

## 3. Setting and Factions

- Year 2030, after the collapse of the known world order.
- Location: Switzerland, **never named**. The topography is real. Names of persons, units and ranks are fictional.
- Two sides: the **Government** (Regierungsmacht) and the **Rebels**.
- The first operation and the first campaign are played with the Rebels. The Government side follows later.
- Weapons and equipment are from the present day. No future technology.

### Faction identity

| | Rebels: "Die Moorkrähen" | Government: "Gruppe Falke" |
|---|---|---|
| Look | Goth, punk and freak style. Individual, improvised. Not a caricature. | Uniform military style, same camouflage, helmet. |
| Silhouette | Different silhouettes and colour accents per figure | Uniform green-grey silhouette with helmet |
| Behaviour | Individual, sometimes impulsive | Disciplined, radio discipline |
| Special means | Molotov cocktails, improvised means | Anti-tank weapons, engineers |

The contrast is a gameplay aid: on the iPad at 200 m the player must see at once who is who.

Characters have a quiet personality: a small AI profile (patience, aggression, cover preference, radio style). Personality must never create hectic behaviour. (`squad-charaktere`)

## 4. Platform and Technical Frame

- **Target platform: iPad.** The game is first of all for playing with friends who already play PUBG Mobile on the iPad.
- **Reference device:** iPad Air 5th generation (M1). Landscape, 1180 × 820 pt.
- **Renderer:** UE5 mobile renderer. Use only means that look the same on Mac and iPad (for example the own sky actor `ASakuraSky`).
- **Input parity:** Touch, controller and mouse/keyboard control the same functions. Only the mapping is different.
- **Development:** MacBook Pro is the main development machine (UE, iOS builds). The Windows PC is used in parallel for maps and objects.
- **Distribution:** TestFlight for friends.
- **Performance budget:** Content must fit the iPad (LODs, instancing, culling, compressed or tiled textures). Measure on the device.

## 5. Squad Architecture

The player controls a squad of persistent characters. The standard is six.

Every character must exist independently within the game world, regardless of whether the player currently controls that character.

Each squad member possesses:

- Individual identity and callsign
- Military specialization (role)
- Primary and secondary equipment
- Individual inventory
- Physical condition
- Health status
- Stamina and fatigue
- Ammunition reserves
- Current position
- Current movement state and posture
- Current assigned orders
- Individual perception
- Communication capabilities
- Character-specific abilities
- AI profile (patience, aggression, cover preference, radio style)

Character specialization must influence gameplay without creating artificial character classes or unrealistic special powers.

### Roles in the game

| Role | Rebels | Government | Function |
|---|---|---|---|
| Team leader | Rabe (player) | Oblt Brand | Leads, binoculars, tactical tablet |
| Rifleman | Nadel | Hug | Assault rifle, assault on a point |
| Machine gunner | Kessel | Moser | Support fire, suppression |
| Sniper | Geist | Keller | Optics, scans sectors, reports precisely, precision fire |
| Medic | Bonbon | Frei | Treats wounded persons |
| Specialist | Funke | Lang | Smoke, grenades, molotov / anti-tank, later traps |

The team-leader figure is selectable by the player (name, look) later.

Possible later roles: reconnaissance specialist, communications and technical specialist, combat engineer as a separate role.

### Squad composition

- The player can configure the own squad in the briefing (1 to 6 members, role per slot). The mission planner defines the default.
- AI squads have 1 to 12 members.
- A mission has up to 8 squads and 40 figures.
- Each member of a squad must have an own name, also when two members have the same role.

All squad members must remain capable of performing basic gameplay actions. Their specializations determine efficiency, available equipment and access to advanced interactions.

No character should exist exclusively as a passive support unit.

## 6. Seamless Character Switching

The player must be able to switch between all squad members during active gameplay.

Character switching must not reset, teleport or reposition characters.

When switching characters:

- The selected character becomes directly player-controlled.
- The previously controlled character returns to AI control.
- Existing character positions remain unchanged.
- Inventory and equipment remain unchanged.
- Health and stamina remain unchanged.
- Environmental conditions remain unchanged.
- Previously assigned orders remain valid unless explicitly overridden.
- The mission continues in real time.

The transition should be fast, intuitive and visually understandable: the picture fades for a short time, and a message names the new figure.

Input:

- Touch: tap on a squad chip selects, double tap switches.
- Keyboard: Tab and 1 to 6.
- Vehicles: switch directly to a seat (Ctrl+1 to 9, seat buttons). An AI comrade in that seat changes place.
- Squad management interface and tactical map.

Aim mode ends when the player switches the figure.

Character switching represents a change of player perspective and control, not a change in the physical game world.

## 7. Direct Character Control

Every squad member must support full direct player control.

The player can perform standard character actions, including:

- Walking, running, sprinting
- Standing, kneeling, prone (prone is mandatory)
- Crawling
- Leaning (open decision)
- Climbing and vaulting (walls, fences, parapets, ground-floor windows)
- Opening and closing doors
- Interacting with objects
- Operating equipment
- Using vehicles
- Managing inventory
- Providing medical assistance
- Communicating with squad members

### Postures and movement rules

| Posture | Movement | Speed | Visibility | Accuracy |
|---|---|---|---|---|
| Standing | walk, run, sprint | high | high | low, very low when moving |
| Kneeling | crouched walk | medium | medium | medium |
| Prone | crawl | very low | low | high |

- Sprint only when standing and with the weapon lowered. A sprinting figure cannot fire.
- Posture changes go between neighbours: standing ↔ kneeling ↔ prone. A change takes time. During the change the figure cannot fire.
- Weapon state: lowered (faster, short delay before firing) or aimed (slower, ready to fire).
- Aim mode: narrower view, less spread, half speed, no sprint. The sniper rifle uses a scope (6×). Without the scope, the sniper rifle is inaccurate.
- Ballistic zeroing can be set by the player.

The movement system should communicate weight, physical momentum and equipment load without becoming unnecessarily restrictive.

Character movement must feel responsive while remaining grounded in believable physical limitations.

The player should be able to alternate between first-person and third-person perspectives. In aim mode the view is always through the eyes of the figure.

## 8. Real-Time Squad Command System

The player must be able to issue orders to individual squad members, selected groups or the entire squad.

The command system must operate independently of the currently controlled character.

Orders can be issued through:

- Tactical map (tablet)
- Command wheel (radial menu on the HUD)
- Context-sensitive interaction
- Direct world interaction ("there": the point the player looks at)
- Squad management interface
- Keyboard, controller and touch shortcuts

### An order has four parts and a time

| Part | Question | Selection |
|---|---|---|
| **Who** | Receiver | one figure, several figures (team), all |
| **Where** | Target | point on the map, optional with waypoints |
| **How** | On the way | speed, formation, fire rule, posture |
| **What there** | Task at the target | hold, observe sector, cover, attack, role task |
| **When** | Start | now, or "on my signal" |

"On my signal" lets several teams start at the same time (for example the MG opens fire and the assault team moves). The signal is one large "Go" button.

### Teams

- Selecting several figures makes a team for this order. The team stays together until it gets a new order.
- Three colour teams for fast selection: Red, Blue, Green. Free to assign. Default: Red "Fire" (MG + sniper), Blue "Assault" (rifleman + specialist), Green "Lead" (team leader + medic).
- A figure without an order follows the team leader in formation.

### Speed and caution

| Level | Speed | Posture | Behaviour |
|---|---|---|---|
| Fast | sprint where possible | standing | shortest path, weapon lowered |
| Normal | run | standing | default |
| Careful | walk | crouched, stops at cover | moves from cover to cover |
| Stealth | slow | kneeling or prone | avoids lines of sight, does not fire first |

### Fire rules

- **Fire at will:** fires at all detected enemies.
- **Return fire only:** fires only when under fire. Default.
- **Hold fire:** never fires on its own. Only reports.

### Formations

Column, line, wedge (default), all-round defence ("Igel"). Spacing narrow or wide. Places by role: team leader in front centre, MG on a flank, sniper at the back, medic at the back centre.

### Order categories

**Movement:** move to position, follow, hold position, regroup, return to formation, enter vehicle, exit vehicle, drive to point (AI driver), move to waypoint, follow waypoint sequence, retreat, cancel movement.

**Behaviour:** remain concealed, maintain formation, observe sector (direction and angle drawn on the map), maintain current position, take cover, act independently, await further instructions, return to previous assignment, posture (free, stand, kneel, prone), fire rule.

**Interaction:** inspect object, open or close door, collect equipment, operate device, provide medical assistance, repair equipment, search area, interact with mission objective.

**Role tasks:**

| Role | Default at the target | Special task |
|---|---|---|
| Machine gunner | goes prone, MG rested, covers sector | Suppress: continuous fire on an area |
| Sniper | prone, observes, reports precisely | Engage target on order, else only report |
| Medic | stays behind the team in cover | Treat: goes to the wounded person when possible |
| Specialist | holds like a rifleman | Smoke, molotov or grenade on a point, later trap |
| Rifleman | cover, secures | Assault: takes a point in close combat |

### Quick commands without the map

In combat there is no time for the map. The command wheel gives: There, Go, To me, Cover, Halt, Formation, Posture, Fire rule.

### Order management

Every order must have a clearly identifiable lifecycle:

- Pending
- Acknowledged
- In progress
- Completed
- Interrupted
- Failed
- Cancelled

The player must receive understandable feedback about the current status of assigned orders (radio messages and lines on the map).

Orders should support sequential execution, allowing the player to create multiple tasks without continuously controlling every character.

One command set has two uses: the player's orders and the waypoint tasks in the mission planner are the same.

## 9. Autonomous Squad Artificial Intelligence

AI-controlled squad members must behave as independent entities rather than extensions of the player character.

The AI must evaluate:

- Assigned objectives
- Current orders
- Environmental conditions
- Character capabilities and AI profile
- Available navigation routes (including the road network for vehicles)
- Nearby characters
- Physical condition
- Available equipment
- Known environmental hazards
- Communication status
- Known enemy contacts

AI-controlled characters must be capable of continuing their assigned activities while the player controls another squad member.

The AI must distinguish between:

- Explicit player orders
- Default behaviour
- Autonomous reactions
- Character-specific responsibilities
- Emergency behaviour

Explicit orders should generally take priority over autonomous behaviour, except when execution becomes impossible or conflicts with critical character conditions.

**Rule of predictability:** The AI interrupts an order on its own in one main case: under fire it takes cover and reports. After that it continues the order.

Allowed autonomous behaviour (it supports the order, it does not replace it):

- Find a fire position with a free line of sight when a reported enemy is not visible (small distance from the hold position).
- Snipers without contact find an observation post with the best free view.
- Open doors on the way. Climb when stuck.
- Throw smoke when wounded.

The player must be informed when an order cannot be completed ("I cannot get through.", "Under fire.").

AI behaviour must be calm and comprehensible. No hectic movement.

The AI must not possess artificial knowledge of the entire game world.

Its decisions must be based on information obtained through perception, communication and previously acquired knowledge.

## 10. Perception, Contact Reporting and Situation Picture

Every AI character must possess an individual perception model.

Perception should include:

- Visual detection (field of view and range per role: sniper far, MG medium, others short)
- Auditory detection (shots, footsteps by posture, vehicles)
- Environmental awareness
- Recognition of known characters
- Memory of previous observations
- Information received from other characters

AI perception must be affected by environmental conditions such as lighting, weather, distance, obstacles, smoke and visibility.

**Fairness rule:** The AI must not see farther than the player in fog or at night. Smoke blocks AI sight.

Information must not automatically become available to every character.

### Contact reporting

- A figure that sees an enemy for a short time reports the contact by radio. The player reports automatically when an enemy is in his view.
- Report format: callsign, contact, number, direction, distance. Example: "Nadel: Enemy spotted! 3 men, west, 210 m."
- A shot or a hit gives only the approximate position of the shooter.
- Reports go only to the own team.

### Situation picture per team

- Each side has an own situation picture: enemy, last known position, time, reporter.
- Reported enemies help the AI: it knows where to look.
- Old contacts fade and drop out.

The game should distinguish between confirmed information, reported information, outdated information and unknown information.

Uncertainty is an essential part of the gameplay experience.

## 11. Open-Ended Mission Design and Mission Planner

Missions must be designed around objectives rather than predetermined sequences.

A mission may contain:

- Primary objectives
- Secondary objectives
- Optional objectives
- Dynamic objectives
- Time-dependent objectives
- Hidden objectives
- Extraction requirements
- Operational restrictions

Objective types: hold zone, capture zone, eliminate enemy, eliminate target persons, reach point, survive, protect person or object, prevent escape.

A zone is captured when at least one living attacker and no living defender is in the zone. If both sides are in the zone, it is contested.

The player must be able to explore different approaches to achieving the objectives.

Mission objectives should interact with the simulation rather than exclusively relying on scripted triggers.

The game should support partial mission success.

Failure to complete an optional objective must not automatically result in complete mission failure.

Mission conditions may change during gameplay based on player actions, environmental events and AI behaviour.

### Mission planner (integral part of the game)

The mission planner is a fixed part of the game from the start. Every player can make own missions. (`missionsplaner`, `missionsplaner-umsetzung`, `missionsplaner-stufe-2-ziele`)

1. **A mission is a file.** All content of a mission is data (JSON), not code: map, rules, environment, squads, roles, loadout, vehicles, waypoints, zones, objectives, triggers, briefing.
2. **We build our own missions with the same planner.** What the planner cannot do does not exist in the game.
3. **Planner and tactical map are the same map.** Same display, same operation, other tools.
4. **The planner runs on the iPad** and can be used with touch.
5. **Test at once:** one button starts the mission, "Back" returns to the planner.
6. A check before saving: start on firm ground, each side has an objective, the mission can end.
7. Sharing: as a file (AirDrop, mail), or through the **mission library on the server**.
8. Triggers are simple "if … then" rules (time, zone entered, losses, objective done → reinforcement, radio message, objective, end). Reinforcement can appear after time or when a zone is entered.

### Mission library (decisions, Christian, 2026-12-01 and 2026-12-05)

- Every player can upload a mission from the planner (button "Hochladen") or from the web planner. With an account, the mission belongs to the account.
- The server checks the file (format, map, squads, size).
- **Uploads are public at once** (decision 2026-12-05; replaces the approval rule of 2026-12-01). Each mission has a share code.
- Players can report a mission. After enough reports the server hides it. A moderator or admin examines it and shows or blocks it (section 28).
- Missions are listed on the homepage (`/missionen/`). The dedicated server loads them for the vote after a match (section 27).

## 12. Persistent Mission Environment

The mission environment must remain active independently of the currently controlled character.

All relevant entities must maintain their state throughout the mission.

Persistent entities include:

- Squad members
- NPCs
- Vehicles
- Equipment
- Doors
- Interactive objects
- Mission objectives
- Environmental damage
- Dropped items
- Character injuries and fallen figures
- Discovered information

Switching characters must never reset the environment.

Objects manipulated by one character must remain in their modified state when another character enters the area.

Actions performed outside the player's immediate field of view must continue to affect the mission environment.

The simulation must support performance optimization without compromising logical world persistence.

## 13. Emergent Gameplay

The game must generate gameplay situations through the interaction of independent systems.

These systems include:

- Character AI
- Environmental simulation
- Navigation and road network
- Perception and contact reporting
- Communication
- Equipment and ballistics
- Inventory
- Vehicles
- Mission objectives
- Weather and fog
- Time of day and sun position
- Character health
- Resource availability
- Sound propagation

Emergent gameplay must not depend exclusively on random events.

Unexpected situations should result from understandable interactions between existing systems. Example: the low sun behind the rebels blinds the enemy; a shot reveals the approximate position; the enemy searches the forest edge; a change of position saves the team.

The same mission should be capable of developing differently during repeated playthroughs, even when its initial objectives remain identical.

The game should encourage adaptation rather than memorization of scripted sequences.

## 14. Combat Gameplay and Weapons

Combat must be integrated into the broader tactical simulation rather than functioning as an isolated gameplay mode.

The combat system should emphasize:

- Believable weapon behaviour and ballistics (gravity, drag, zeroing, ricochet)
- Physical vulnerability (hit zones: head very dangerous, limbs less)
- Equipment limitations
- Ammunition management
- Character condition
- Environmental interaction (cover, leaves, smoke, fire)
- Suppression as a game mechanic (bullets near a figure tell it that it is under fire)
- Situational awareness
- Coordination between squad members

### Arsenal

- Present-day weapons: Swiss Army, US and European, Russian weapons.
- Rebels additionally: molotov cocktails and improvised means.
- Classes: assault rifles, machine guns, sniper rifles, hunting rifles, pistols, launchers, mortars, fragmentation grenades, smoke grenades, incendiary.
- Weapon values are data (`Waffen.json`). A change does not need a new compile. (`waffen-system`)

Combat should have meaningful consequences.

Characters must not automatically recover from injuries simply because a combat encounter has ended.

The game should avoid excessive health pools, unrealistic damage absorption and artificial enemy difficulty based exclusively on increased health. No health bars as "hit points" for the player figure.

Difficulty should primarily result from the complexity of the situation, environmental conditions, AI behaviour and available resources.

## 15. Health, Injury and Medical System

Every character must possess an independent health and injury model.

The system should distinguish between:

- Healthy
- Lightly injured
- Severely injured
- Incapacitated (wounded on the ground, waits for the medic)
- Unconscious
- Deceased

Injuries may influence movement, stamina, equipment handling and interaction capabilities.

Medical treatment should require appropriate equipment, character availability and time. The medic kneels next to the wounded person and reports the condition ("stable", "critical").

When the player figure is down: the screen edge pulses red, the picture loses colour, fire and aim are locked. Orders and the map stay available.

Incapacitated squad members remain part of the mission environment.

The player must decide how to respond to their condition while considering the remaining mission objectives.

The loss of a squad member should not automatically end the mission unless explicitly required by the mission design.

## 16. Inventory and Equipment

Each character must possess an independent inventory.

Equipment should have meaningful physical and functional properties.

Inventory management must consider:

- Equipment weight (the briefing shows the total mass)
- Carrying capacity
- Available storage
- Ammunition
- Medical supplies
- Communication equipment
- Specialist tools
- Consumable resources
- Mission-specific objects

Loadouts are data. Priority: command line, briefing selection, mission file, `Ausruestung.json`, built-in defaults. The role gives the default. "Standard" restores it.

Equipment can be transferred between squad members.

Dropped equipment remains within the persistent mission environment.

Character specialization may influence equipment efficiency or available interactions.

The player must manage the squad's resources collectively rather than treating each character as an isolated gameplay unit.

## 17. Vehicles and Transportation

Vehicles must exist as independent, interactive entities within the game world.

Present vehicles: Mowag Eagle IV (4 seats, armoured, 3 seats can fire), Pinzgauer 712 M 6×6 (12 seats, only the co-driver fires), Blackhawk helicopter (AI flight, landing, troop transport). Rebels use the same vehicles, painted earth brown.

Vehicle gameplay should support:

- Driver positions
- Passenger positions
- Firing positions with limited arcs ("NO FIELD OF FIRE" outside the arc)
- Entering and exiting
- Character switching between occupants and seats
- Equipment transportation
- Vehicle condition and damage
- Fuel availability
- Cargo inventory

Rules:

- Controls like PUBG Mobile, on Mac and iPad.
- When the team leader is not the driver, he sets the target on the map and the AI driver drives there.
- AI drivers use the road network (data from swissTLM3D). They stop before the crew dismounts.
- Comrades with the order "follow" board with the team leader and dismount with him.
- Only exposed occupants can be hit (for example the man in the roof hatch).

AI-controlled squad members must be capable of interacting with vehicles and executing appropriate transportation orders.

Vehicles must remain part of the persistent environment after the player exits them.

Vehicle functionality should be integrated into the general interaction and command systems. The mission planner sets type, number and "mounted or not" per squad.

## 18. Tactical Map and Operational Awareness

The tactical map represents the player's operational management interface.

**The tactical map is a tablet in the game world.** It runs in real time. When the player uses it, the figure kneels and stays vulnerable.

**Map style: the original swisstopo national map 1:25,000** (Landeskarte). No satellite image in the planning views. Source credit "© swisstopo" in the legend. The same map is used in the briefing, the tactical map and the mission planner.

It must provide access to available mission information without revealing information that has not been discovered.

The tactical map should display:

- Terrain, roads, paths, buildings, forest, water
- Known squad positions with view direction and posture
- Character status
- Current assignments (running orders as lines)
- Vehicles of the own side with their target
- Mission objectives and zones
- Waypoints
- Planned routes
- Own markings
- Known points of interest
- Reported observations
- Last known enemy positions ("last seen", fading)
- Relevant environmental information

Enemies appear only after a squad member has seen and reported them.

Operation: select figure or colour team → tap point → select task in the ring menu → (sector: drag direction) → now or on signal. Zoom and pan are available.

The player must be able to select individual squad members directly from the map.

The map should support the creation, modification and cancellation of orders.

Information must be visually differentiated according to its reliability and age.

The tactical map is a functional gameplay tool, not merely a navigation screen.

## 19. User Interface and Interaction Design

The interface must support two complementary gameplay perspectives.

### Direct Control Mode

The player experiences the mission from the perspective of the currently selected character.

The interface prioritizes immediate information:

- Character condition
- Equipment
- Ammunition
- Current interaction (buttons appear only when possible, for example DOOR, CLIMB, ENTER)
- Communication (radio as subtitles)
- Immediate objectives
- Relevant squad notifications
- Compass with contact markers

### Tactical Command Mode

The player manages the entire squad through the tablet.

The interface prioritizes:

- Squad overview
- Character selection
- Individual assignments
- Tactical map
- Order management
- Resource overview
- Mission status
- Character-specific information

The player must be able to transition between both modes without unnecessary interruption.

### Binding GUI decisions

- **HUD variant B (calm and tactical).** Fire button appears only in aim mode. One posture button. Command button next to the stick. Squad row under the compass. Radio as subtitles at the bottom.
- The HUD fades to 30 % after about 4 s without input. A touch gives 100 % at once.
- **Button language "Zifferblatt":** circle with a thin ring and four ticks. Fill 80 % anthracite. State colours: Sakura (selection), amber (orders, objectives), red (fire).
- **Colours:** Paper #ECE8DB, Muted #B7B3A4, Sakura #F0A6B8, Amber #E9B949, Red #F07468, Blue #7DB3F0, Green #86CF8A. Red never as small text.
- **Font:** Barlow and Barlow Condensed.
- **Sakura blossom** is the brand of the game: logo, app icon, loading indicator, start point of the player squad, selection mark. Apply it everywhere in the GUI.
- Touch targets: button plus 8 pt, at least 12 pt between buttons.
- HUD layout editor: all buttons can be moved. Left-hand mode mirrors the layout.
- Screens: main menu, missions, campaign, multiplayer lobby, briefing (with squad and loadout), pause, settings, end of mission (result in words, objectives, state of each figure; in multiplayer also the vote for the next mission).

The interface should remain usable with mouse and keyboard, controller and touch-based input.

The underlying gameplay functionality must remain consistent across input methods.

## 20. Time Management

The simulation operates in real time.

**Decision (project):** The tactical map has no pause and no slow motion. The world continues while the player gives orders. This agrees with the multiplayer and with the design pillar "Calm and control": calm comes from few, clear orders and calm AI, not from stopping time.

Time for planning comes from the mission design:

- A **planning phase** at the start of a mission (set in the mission file). The enemy is still far away. The player positions the squad and prepares orders.
- Orders "on my signal" let the player prepare several orders and start them together.

The pause menu (single player) stops the game, but it is not a planning tool. In multiplayer the pause menu does not stop the game. Its button reads "Server verlassen". A dedicated server stops the clock only when no player is connected.

Time-management functionality must not compromise the consistency of character state or mission persistence.

## 21. Communication System

Communication must function as a gameplay system.

Squad members should communicate relevant information, including:

- Order acknowledgement ("Kessel, understood, moving to A.")
- Task completion ("MG in position, sector northeast.")
- Task failure ("Cannot get through.")
- Character condition ("I am hit.")
- Resource limitations ("Ammunition low.")
- Environmental observations and contacts
- Requests for assistance (medic asks if she may go to a wounded person)
- Changes in mission status (reinforcement arrived)

Communication should be concise, context-sensitive and in the style of the character. Contact format is always the same: number, direction, distance.

The system must avoid repetitive or unnecessary notifications (collect contacts of the same moment in one message, limit the frequency).

The player must be able to understand the status of the squad without constantly switching between characters.

Communication availability may depend on character equipment and mission conditions.

Mission radio messages can be triggered by events (time, vehicle stops, target person falls, victory). Voices come later. Now: radio sound and subtitles.

## 22. World, Maps and Atmosphere

### Terrain from real data

- Terrain from swisstopo data (swissALTI3D height model, swissTLM3D vectors, swissimage). Roads, buildings and vegetation follow the data. Names in the game are fictional.
- Region: Reuss valley in the Freiamt (Bremgarten, Zufikon, Oberwil-Lieli, Rottenschwil). Grid of 500 m tiles (13 × 7).
- Work order: large and rough first (terrain), then roads and paths, then vegetation and buildings.
- Marshes and wetlands along the Reuss must be exact.

### Maps

| Map | Size | Content |
|---|---|---|
| Geisshöfe | 1 km² | Farms, Reuss, forest edge. Demo and campaign act 1 |
| Brückenkopf | about 4.5 × 2 km | Reuss bend, bridge, ARA, Rottenschwil, Unterlunkhofen. Campaign act 2 |

- Buildings can be entered. Doors open and close.
- Missions belong to a map. A mission start loads the correct level.

### Atmosphere

- **Realistic world.** No test light.
- Sky, weather and times of day are the same system on all maps.
- Times of day: morning, (afternoon), noon, evening, night. Weather: clear, clouds, fog. Free combinations. The mission file sets the mood.
- Fog lies in the river valley and moves with the wind. The sun position is a tactical factor (who looks into the low sun sees less).
- Lamps turn on at dusk.

## 23. Audio

- Sound is part of perception: shots, footsteps (louder when sprinting, quiet when kneeling or prone), vehicles, doors.
- **Sound needs time** (343 m/s). Far shots are heard later.
- Bullets near the listener make a crack or a whizz.
- Ambient sound per location: field, river, forest.
- Radio sound with each radio message.
- Now: synthetic placeholders. Later: real recordings (check licences), voices, music.

## 24. Core Gameplay Loop

The fundamental gameplay loop consists of:

1. Observe the environment.
2. Gather available information.
3. Evaluate the current situation.
4. Define immediate objectives.
5. Select appropriate squad members.
6. Assign individual or collective tasks.
7. Assume direct control where necessary.
8. Execute assigned activities.
9. Monitor squad and mission status.
10. Evaluate the outcome.
11. Adapt to changing conditions.
12. Continue towards mission completion.

In the game: open the tablet and position → give orders → the team executes, the player observes → switch into a figure and act when necessary → report contact, attack or hold → back to the tablet.

This loop must remain active throughout the mission.

The player should continuously alternate between direct participation and squad-level decision-making.

## 25. Mission Progression, Consequences and Campaign

Player decisions must influence subsequent gameplay.

Possible consequences include:

- Changes in available resources
- Character injuries
- Equipment loss
- Changes in mission objectives
- Changes in environmental conditions
- Changes in NPC behaviour (for example the enemy searches the area after a shot)
- Loss of transportation
- Delayed mission progression
- Partial mission success
- Additional mission requirements

The game must avoid treating every imperfect decision as an immediate failure.

Consequences should create new gameplay situations and encourage adaptation.

### Campaign

- A single-player campaign tells a story through all maps. First campaign: **"Nebel über der Reuss"**. (`kampagne-nebel-ueber-der-reuss`)
- Act 1 (Geisshöfe): a two-man rebel sniper team at the forest edge. Three missions at the same place, late afternoon, fog, low sun. The sun sinks from mission to mission. The enemy answer grows: officers in an Eagle → a squad in a Pinzgauer → an elite team from a Blackhawk.
- Act 2 (Brückenkopf): proposal, not yet confirmed.
- A campaign is a list of mission files plus texts between missions. The next mission opens after a victory. Progress is saved.
- Losses are not carried to the next mission (option "hard campaign" later).

## 26. Save and Load System

The save system must preserve the complete relevant mission state.

Saved information must include:

- Character positions
- Character conditions
- Individual inventories
- Active orders
- Pending orders
- AI states
- Vehicle states
- Mission progression
- Environmental modifications (doors, dropped items)
- Discovered information (situation picture)
- Currently controlled character
- Simulation time

Loading a saved mission must restore a logically consistent simulation state.

The save system must not rely exclusively on predetermined checkpoints.

Also saved across sessions: campaign progress, last played mission, HUD layout, settings.

## 27. Multiplayer

**Decision (project): multiplayer is part of the game from the start.** 2 to 4 players. Cooperative and PvP.

- Server-authoritative. The server calculates hits, AI and mission logic. The iPads are clients.
- Dedicated server on the own VPS. A listen server is possible for local tests.
- Join with a lobby code. No matchmaking service.
- **Account (since release 0.2.10, 2026-12-20):** a player needs an account with name and password (no e-mail). The game server lets only players with a valid join ticket in. Name and statistics come from the account.
- A player takes a free figure (AI) of a squad of the own side. When a player leaves, the AI takes the figure again.
- **Command authority:** the player in the team-leader slot leads the squad. If that slot is free or dead, the player with the next lowest slot leads.
- Contacts and the situation picture replicate only to the own side.
- The server replicates the mission to all players. The clients do not need the mission file beforehand.
- The fundamental gameplay experience must be the same in single player and multiplayer.

### Next mission: vote (decision, Christian, 2026-12-01; mode setting 2026-12-21)

- After each match on the dedicated server, the players vote for the next mission. This replaces "the host selects the mission".
- **Server module (decision 2026-12-21):** the admin sets the mode after the match: vote (default), always the default mission, or the same mission again. With a fixed mode, the end screen shows only this mission and no vote.
- The end screen shows 3 options for 30 s: the current mission, approved uploads from the library, shipped missions. The options do not include training missions, missions without a playable squad, or missions on a map that the server does not have.
- Most votes win. A tie is decided at random. Without votes, the first option (the current mission) starts.
- When all players leave, the server goes back to the **default mission** after 10 s (decision 2026-12-21). Without a default mission, it restarts the current mission.
- At the start of the server process, the server loads the default mission.

### Admin rights in the game (decision, Christian, 2026-12-21)

- Moderators and admins (section 28) get these rights on the running server: kick a player (and ban the account), change or restart the mission (skip the vote), send a message to all players as "Zentrale".
- The server gets the role of a player from the account check at the join. The server, not the client, decides.
- Status: built and tested on the Mac (2026-12-21). Release 0.2.11 is open.

Character ownership, squad membership, inventory state, orders and world interactions must be replicable in every new feature. A feature that works only in single player is not finished.

Multiplayer-specific complexity must not block a functional single-player prototype: build solo first, but always with replication in mind.

## 28. Server, Telemetry and Homepage

- One installation on the own VPS: homepage with player wiki and mission library, statistics (Grafana), game server. Domain: `zentralesakura.systems` (`stats.` for Grafana).
- No Gitea (decision, Christian, 2026-11-30).

### User roles (decision, Christian, 2026-12-21)

| Role | Rights |
|---|---|
| Player | Play, upload missions, report missions. Each account has this role. |
| Moderator | Examine reports, show or block missions, ban and unban player accounts. |
| Admin | All moderator rights, assign roles, reset passwords, delete accounts, protocol, live map of both sides. |

- Christian is the only admin at the start. He gives other roles on `/admin/`.
- Staff sign in on `/admin/` with their account name and password (no second factor; decision of Christian). New passwords of staff have at least 12 characters.
- The old admin key stays on the server as an emergency key only.
- Each staff action goes into the table `admin_log` (time, name, action, target, reason).
- Protections: nobody can change the own role, and the last admin cannot be removed, banned or deleted. Moderators cannot act on staff accounts.

### Server module (decision, Christian, 2026-12-21)

- Only admins use it (`/admin/`, section "Server").
- Settings per game server: default mission, mode after the match, server name, maximum players (1 to 16).
- Commands: load a mission now (also on another map), restart the mission, message to all, kick, ban, restart the game server process.
- The game server gets settings and commands from the API every 5 s (`/v1/server/sync`). If the game server does not take a process restart within 20 s, a watcher on the VPS restarts the container.
- Details: `server-modul`.
- Installation as one package with a deploy script.
- **Telemetry from the start:** play time, commands, switches, contacts, shots, hits, losses, positions. Purpose: find out how players play and derive new scenarios and balance changes.
- Only the game server sends events (not the clients).
- Privacy: only pseudonymous player IDs, no device or location data, players are informed, server in Germany. The homepage has no cookies and no tracking.
- Telemetry must never block the game.

## 29. Technical Gameplay Architecture

The game should be developed using a modular, data-driven architecture within Unreal Engine 5 (C++).

Core gameplay systems should remain logically independent while communicating through clearly defined interfaces.

The architecture should include:

- Character System (postures, aim, vault, doors)
- Squad Management System
- Character Possession System
- AI Controller System
- Command and Order System
- Navigation System (NavMesh and road network)
- Perception and Contact System (situation picture per team)
- Inventory System
- Equipment and Weapon System (armory, ballistics, explosives, FX)
- Health and Injury System
- Interaction System
- Vehicle System
- Communication System (radio)
- Mission Management System (mission file, planner)
- Objective System (zones, target persons)
- Campaign System
- Map Registry (level, map texture, coordinates)
- Atmosphere System (sky, sun, fog)
- Audio System
- World State Management
- Save and Load System
- Tactical Map System
- User Interface System
- Input Management System
- Network and Telemetry System

### Data instead of code

| Data | File |
|---|---|
| Missions | `*.json` (mission format v1) |
| Weapons | `Content/Sakura/Daten/Waffen.json` |
| Loadouts | `Content/Sakura/Daten/Ausruestung.json` |
| Road network | `Content/Strassen/<map>.json` |
| Maps | entry in `SakuraMaps::All()` plus map texture |

Gameplay data should be separated from presentation logic.

Character definitions, equipment configurations, mission objectives and behavioural parameters should be configurable through reusable data assets.

The architecture must avoid unnecessary dependencies between individual gameplay systems.

## 30. Visual and Asset Quality

- Target: a realistic, beautiful world. Atmosphere and visual beauty are a focus.
- Characters: natural and detailed. Benchmark: "as natural as GTA 6". Skeleton and animation, no rigid figures. Generated figures need a clear A-pose.
- Vehicles: detailed inside and outside, true to the real models.
- Sources: own Blender models, AI 3D generation (Meshy), Mixamo animations, purchased DAZ3D assets. Use an asset only with a valid licence for games (for example DAZ Interactive License).
- Everything must fit the iPad budget (LODs, triangle limits).

## 31. Development Principles

- **Reproducible:** everything that can be repeated runs as a script (`Gelaende/scripts/`). No manual clicks that nobody can repeat.
- **Backup before each large change** (`_sicherung/Source_<date>_vor_<topic>`).
- **Test with evidence:** log lines and photos (`?Foto…` options). Say clearly what was tested and what was not tested.
- **Record decisions:** each topic has a project document. Decisions by Christian are marked as decisions, proposals as proposals.
- **Technical documents** (changelogs, runbooks, technical write-ups) are in English according to ASD-STE100.
- Solo project: keep content small, keep technology clean.

## 32. Explicit Design Restrictions

Operation Sakura must not become:

- A conventional linear corridor shooter
- A hero shooter with artificial special abilities
- A scripted cinematic action game
- A traditional real-time strategy game
- A turn-based tactical game
- An arcade shooter with unlimited resources
- A game dependent on predetermined mission solutions
- A collection of disconnected gameplay sequences

Also forbidden:

- Future technology or fantasy weapons
- Naming Switzerland in the game
- A pause in the tactical map
- AI with knowledge it did not perceive or receive
- Hit-point bars and auto-healing
- Hectic, nervous AI behaviour
- Features that exist only outside the mission planner (for missions)
- Satellite image instead of the national map in the planning views

The game must preserve the relationship between direct character control, squad management and persistent world simulation.

## 33. Target Player Experience

The player should experience the feeling of being part of a coordinated military unit while simultaneously maintaining responsibility for the entire squad.

The player is both an active participant and an operational decision-maker.

Every squad member represents a meaningful gameplay perspective.

Every mission represents a dynamic operational problem rather than a predetermined sequence of actions.

The game should reward observation, preparation, coordination, creativity and adaptability.

Playing together with friends on the iPad must feel natural: join with a code, take a place in the squad, play.

The defining characteristic of Operation Sakura is the continuous transition between individual action and collective squad management within a persistent, systemic and open-ended game world.

**The squad is the protagonist. The battlefield is the sandbox. The mission is the objective. The player determines the solution.**

## 34. Open Decisions

1. Optional tactical pause as a single-player aid? (v1.0 proposed it; the project decision is real time.)
2. Extra roles (reconnaissance, communications) in addition to the six roles?
3. Leaning around corners, dive from standing to prone?
4. Prone in water and marsh: allowed, slowed or blocked?
5. Do the player's own figures always show on the map, or only with radio contact?
6. Government: same orders, or more discipline ("on order") than the rebels?
7. Multiplayer: may a player command figures of another squad, or only share markings?
8. Real place names on the national map vs. fictional names in the game.
9. Campaign act 2 as proposed? Hard campaign (losses carried over)?
10. Aim assist for touch: gyro, aim assist, how strong?
11. Fuel and vehicle damage: when, how detailed?

## 35. Current Gaps Against the Manifest (2026-12-01)

Items where the game does not yet agree with the manifest. Source: "Open" sections of the project documents.

| Section | Gap |
|---|---|
| 8 | Waypoints in missions have no speed, posture and fire rule. Allied AI squads cannot be commanded. |
| 8 | Order lifecycle (pending … cancelled) is not visible as a status. |
| 9 | Cover is not evaluated when the AI advances. AI does not defend a zone with intent. |
| 10 | AI sees as far in fog and at night as in daylight (fairness rule broken). |
| 10 | Enemy vehicles are not reported as contacts. |
| 10, 27 | Situation picture per side in multiplayer: installed (2026-12-01), not tested with 2 clients. |
| 5 | Members with the same role have the same name. |
| 7 | No own animations for kneeling, prone, climbing, aim (partly). Leaning is open. |
| 11 | Triggers have few conditions and actions. One zone only. |
| 11 | Mission library: no approved mission on the server yet. |
| 14 | No suppression effect on aim yet. AI does not use aim mode. |
| 15 | Unconscious state and treatment flow incomplete. |
| 16 | Equipment transfer and pick-up from the ground are missing. |
| 17 | Vehicles cannot be destroyed. No fuel. No seat animations. Pinzgauer tarp stops bullets. |
| 18 | No own markings. Map does not follow contacts. |
| 21 | No voices. Mission radio triggers missing. |
| 22 | Time of day does not change during a mission. Rain, wind, snow are missing. |
| 23 | Sounds are synthetic placeholders. |
| 25 | Campaign system (list, unlock, progress) not built. |
| 26 | Save and load during a mission not built. |
| 27 | Multiplayer module installed, Mac build OK (2026-12-01). Not tested with 2 clients. No game server on the VPS: the Linux server build needs an engine from source code. (Status 2026-12-21: game server 0.2.10 runs on the VPS; the details are in the release documents.) |
| 27, 28 | Admin rights in the game and the server module need the game server 0.2.11 (release open). |
| 30 | Characters not yet at the target quality. Blackhawk is a grey box in iPad builds until licence assets are in. |

## 36. Manifest Checklist (apply to every change)

Before and after each change, check:

1. **Squad as protagonist:** Does it work for every squad member, also under AI control?
2. **Real time and persistence:** Does the world continue? Does state survive a switch?
3. **No omniscience:** Does the AI use only perceived or reported information? Same limits as the player (fog, night, smoke)?
4. **Order:** Can the player order it (map and command wheel)? Does the order give feedback by radio?
5. **Mission planner:** Can it be set in the mission file and in the planner?
6. **Data, not code:** Are values in data files?
7. **Multiplayer:** Is it server-authoritative and replicated?
8. **iPad:** Does it work with touch? Does it fit the performance budget? Does it look the same in the mobile preview?
9. **Calm and control:** Does it make the game more hectic? If yes, change it.
10. **Vulnerability:** No hit-point fantasy, no auto-healing?
11. **Setting:** Present-day technology only? Switzerland not named? Fictional names?
12. **GUI:** HUD B, button language, colours, Barlow, Sakura blossom?
13. **Map:** National map 1:25,000 in planning views?
14. **Realism:** Realistic look, no test light?
15. **Telemetry:** Is there an event for it, if it helps balance?
16. **Evidence:** Backup made? Tested with log or photo? Untested items stated?
17. **Documentation:** Project document updated? Manifest updated if a decision changed?
