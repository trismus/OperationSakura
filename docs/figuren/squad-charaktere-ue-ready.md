# Squad-Charaktere: UE-ready (Rig und Export, 18.11.2026)

Alle 12 Figuren sind geriggt und als FBX mit Texturen exportiert. Zielgerät ist das iPad Air 5, die Einstellungen sind darauf ausgelegt.

## Ergebnis pro Figur
`~/Pictures/Operation Sakura/UE_Export/<ID>/` enthält:
- `SK_<ID>.fbx` — Mesh + Skelett, 20'000 Dreiecke, Höhe nach Factsheet, Füsse auf z = 0, Blick nach −Y
- `T_<ID>_BC.png` 2048² (Basisfarbe), `T_<ID>_N.png` 1024² (Normal), `T_<ID>_ORM.png` 512² (R leer, G Rauheit, B Metall)

Höhen laut Factsheet umgesetzt: Rabe 1,84 · Nadel 1,72 · Kessel 1,90 · Geist 1,68 · Bonbon 1,72 · Funke 1,78 · Brand 1,82 · Hug 1,76 · Moser 1,85 · Keller 1,80 · Frei 1,70 · Lang 1,80 m.

## Skelett
33 Bones, davon 25 verformend, mit **exakt den Bone-Namen des UE5-Mannequins**: `root`, `pelvis`, `spine_01`–`spine_05`, `neck_01`, `neck_02`, `head`, je Seite `clavicle_/upperarm_/lowerarm_/hand_` und `thigh_/calf_/foot_/ball_`, dazu die IK-Bones `ik_foot_root`, `ik_foot_l/r`, `ik_hand_root`, `ik_hand_gun`, `ik_hand_l/r`.

Weggelassen: Twist-Bones und Finger. Beides kostet auf Mobile Bones und Rechenzeit und bringt bei dieser Auflösung fast nichts. Finger können später nachgerüstet werden, falls Waffenhaltung das verlangt.

**Alle 12 haben dieselbe Hierarchie.** Dadurch teilen sie sich in Unreal ein einziges Skeleton-Asset: ein IK-Retargeter vom Mannequin genügt, und alle Animationen gelten für alle Figuren.

## Gewichte
Die automatische Gewichtung von Blender (Bone Heat) scheitert, weil die reduzierten Meshes in tausende lose Teile zerfallen (Rabe: 4289 Stücke). Das ist eine Folge der starken Reduktion von ~2,4 Mio. auf 20'000 Dreiecke; Verschmelzen doppelter Punkte hilft nicht, die Teile liegen wirklich getrennt.

Ersatz: abstandsbasierte Gewichtung mit räumlicher Glättung (`Skripte/weights.py`). Für jeden Punkt der Abstand zu allen Bone-Segmenten, Gewicht ∝ 1/d⁴, danach drei Glättungsdurchgänge über die 10 räumlich nächsten Punkte, zuletzt auf **4 Einflüsse pro Punkt** begrenzt (Mobile-Grenze). Funktioniert unabhängig von der Topologie.

Qualitätsmass: Testpose mit angewinkeltem Arm, gehobenem Bein, gebeugtem Rumpf, gedrehtem Kopf; gemessen wird, wie viele räumliche Nachbarpaare sich über das 2,5-fache dehnen.

| Figur | gedehnt | Figur | gedehnt |
|---|---|---|---|
| Nadel | 0,4 % | Brand | 1,2 % |
| Rabe | 0,9 % | Lang | 1,2 % |
| Geist | 1,1 % | Funke | 1,3 % |
| Hug | 1,1 % | Bonbon | 1,6 % |
| Keller | 1,1 % | Moser | 2,1 % |
| Kessel | 1,2 % | **Frei** | **3,1 %** |

Frei und Moser sind die schwächsten. Die Ausreisser sind einzelne losgelöste Splitter, keine Flächen. Sichtprüfung an Rabe, Frei, Moser und Bonbon: Arme, Beine, Rumpf und Kopf folgen sauber, Mantel und Weste bewegen sich mit.

## iPad-Budget (Schätzung, nicht gemessen)
Mit ASTC 6×6 und Mipmaps rund **3,3 MB Texturen pro Figur**, also ~39 MB für alle 12, dazu ~15 MB Meshes inklusive LODs. Dreiecke: 12 × 20'000 = 240'000, wenn alle gleichzeitig auf LOD0 stehen — mit LODs in der Praxis deutlich weniger.

Möglichkeiten zum Zusammenlegen, falls es knapp wird:
1. **Basisfarbe der sechs Falken auf 1024²** — sie tragen dieselbe Uniform, das Gesicht trägt den Unterschied. Spart etwa 11 MB, einfach umzusetzen.
2. **Gemeinsamer Atlas für die Falken** — alle sechs in eine 2048²-Textur neu backen. Spart etwa 12 MB, kostet aber Schärfe (je Figur effektiv ~835²).
3. Schon umgesetzt: **ein Skeleton für alle**, spart Animationsarbeit und Speicher.

## Dateien und Skripte
- `Skripte/lod_pipeline.py` — Reduktion auf 20k, UV, Backen von Farbe/Normal/ORM, FBX
- `Skripte/lod_from_original.py` — lädt eine Figur aus `Originale/` und ruft die Reduktion auf
- `Skripte/weights.py` — abstandsbasierte Gewichtung mit Glättung
- `Skripte/rig_pipeline_v2.py` — Skelett, Gewichte, Qualitätsmass, Texturgrössen, FBX-Export
- `Skripte/ue_import_sakura.py` — Import nach Unreal (Original). Lief mit einer kleinen Korrektur, siehe «Import erledigt»
- `Gelaende/scripts/140_import_figuren.py` — angepasste Kopie, die tatsächlich lief (QUELLE fest, Mesh-Name `SKM_<ID>`, Logdatei nach `_log/figuren.txt`)
- `Skripte/rig_log.txt` — Protokoll des letzten Laufs

## Import erledigt (18.11.2026)
Alle 12 Figuren sind in Unreal unter `/Game/Sakura/Characters/<ID>/` importiert: je `SKM_<ID>` (Skeletal Mesh) plus `T_<ID>_BC/N/ORM`, vier LOD-Stufen, alle am gemeinsamen `/Game/Sakura/Characters/SK_Sakura_Skeleton`. Protokoll: je Figur «Tex 3/3, LODs ja».

Korrektur am Skript: Das Original lädt den Mesh als `SKM_<ID>`, benennt beim Import aber nichts um — Unreal nennt den Mesh nach der FBX-Datei `SK_<ID>`, dadurch wären Texturen, LODs und die Skeleton-Weitergabe fehlgeschlagen. Die gelaufene Kopie `140_import_figuren.py` setzt deshalb `destination_name = SKM_<ID>`. Dieselbe Zeile im Original nachziehen, falls es nochmal gebraucht wird.

Material fehlt noch: die Meshes erscheinen vorerst grau, weil kein Material zugewiesen ist (Import mit `import_materials=False`). Erst mit dem Mobile-Material (unten) werden die Texturen sichtbar.

## Offen
- IK-Retargeter vom Mannequin auf `SK_Sakura_Skeleton` anlegen, dann die vorhandenen Animationen (Idle, Jog, Death) übertragen.
- Mobile-Material bauen: Basisfarbe + Normal + ORM, dazu der Parameter `Paint Tint` für die Erkennungsfarben wie beim Mannequin. Danach als Material-Instanz je Figur die drei Texturen einhängen.
- Frei und Moser bei Bedarf nachbessern: stärkere Glättung oder ein weniger stark reduziertes Mesh.
- Waffen und Rucksack als eigene Module an `ik_hand_gun` bzw. an den Rücken hängen.
- Meshy-Remesh steht weiterhin offen; damit würden die Meshes nicht mehr zerfallen und die Gewichtung könnte auf Bone Heat umgestellt werden.
