# Work with the repository from more than one computer

Purpose: This runbook tells you how to use the repository `trismus/OperationSakura` for the documentation,
the work steps and the state of the project. It applies to the MacBook Pro, the Windows PC and each Claude session.

Scope: Documentation, scripts, mission data and server code. The Unreal project is not in the repository.

Prerequisites:

- Git 2.40 or later.
- Git LFS. Install it with `git lfs install`.
- Read and write access to `github.com/trismus/OperationSakura`.

## 1. The two computers

| Computer | Project folder | Main task |
|---|---|---|
| MacBook Pro | `~/Operation Sakura` | Unreal, iOS builds, releases, server |
| Windows PC | `C:\Users\admin\Documents\OperationSakura` | Maps, objects, Blender |

The repository is the project folder. The Unreal project `Sakura/` stays in this folder, but Git ignores it.
Each computer keeps its own Unreal project.

WARNING: Do not put the Unreal project into Git. GitHub blocks files larger than 100 MB outside Git LFS.
The free Git LFS quota is 10 GiB of storage and 10 GiB of download for each month.

## 2. Clone the repository on a new computer

1. Open a terminal.
2. Go to the folder that must contain the project.
3. Enter `git lfs install`.
4. Enter `git clone https://github.com/trismus/OperationSakura`.
   Result: Git makes the folder `OperationSakura` with all documents and scripts.
5. Copy or build the Unreal project `Sakura/` in this folder.

## 3. Start a work session

1. Go to the project folder.
2. Enter `git pull`.
   Result: Git brings the changes of the other computer.
3. If Git reports a conflict, go to section 6.
4. Open `STATUS.md` and read the current state.

## 4. End a work session

1. Enter `git status` and examine the list of changed files.
2. Enter `git add` with the files that belong to this session.
3. Enter `git commit -m "<topic>: <what changed>"`.
4. Enter `git push`.
5. If the push fails, enter `git pull --rebase` and then `git push` again.

NOTE: Write each commit message in the same form: the topic, a colon, then the change. Example:
`Dunkler Wald: Innenausbau der 50 Haeuser`.

## 5. What goes into the repository

| Content | In the repository | Folder |
|---|---|---|
| Project documents and decisions | Yes | `docs/` |
| Release notes | Yes | `docs/releases/` |
| Scripts for terrain, Blender and Unreal | Yes | `tools/` |
| Mission and campaign files (JSON) | Yes | `daten/` |
| Weapon and loadout data (JSON) | Yes | `daten/` |
| Homepage, web planner and server code | Yes | `server/` |
| Source data and derived map data | Yes | `Gelaende/` |
| Unreal project with content and assets | No | stays local |
| Build archives and `.xcarchive` files | No | stays local |
| Backups in `_sicherung/` | No | stays local |
| Log files | No | stays local |
| Keys, passwords and the VPS access | No | never |

WARNING: Do not put keys, passwords or the folder `.vps-zugang/` into the repository. The repository is private,
but a private repository is not a safe place for credentials.

## 6. Repair a conflict

A conflict comes when the same file changed on both computers.

1. Enter `git status` and find the files with the state "both modified".
2. Open each of these files.
3. Find the marks `<<<<<<<`, `=======` and `>>>>>>>`.
4. Keep the correct text and remove the three marks.
5. Enter `git add` with the file.
6. Enter `git commit`.

NOTE: Conflicts are rare if the Mac and the Windows PC work on different folders.

## 7. How Claude uses the repository

- Each Claude session clones the repository again. The clone is temporary.
- Claude reads `STATUS.md` first, then the document of the topic.
- Claude writes the changes to a branch or to `main` and then pushes them.
- The project documents in the Claude project stay the working memory. The repository is the archive.
  Claude mirrors a changed document to `docs/` in the same session.

## 8. Mirror the project documents

1. Read the document in the Claude project.
2. Write it to the correct folder in `docs/`. Section 9 gives the folders.
3. Keep the file name of the project document.
4. Commit the change with the message `Doku: <document name>`.

## 9. The folders in `docs/`

| Folder | Content |
|---|---|
| `docs/` | The gameplay manifest and this runbook |
| `docs/konzept/` | The concept of the game |
| `docs/karten/` | The four maps, the terrain, the vegetation and the atmosphere |
| `docs/figuren/` | The characters, the setcards, the rig and the postures |
| `docs/fahrzeuge/` | The vehicles |
| `docs/waffen/` | The weapons and the equipment |
| `docs/gui/` | The HUD, the briefing, the menu and the mockups |
| `docs/gameplay/` | The orders, the AI, the medical system and the movement |
| `docs/missionen/` | The missions, the mission series and the campaigns |
| `docs/planer/` | The mission planner and the campaign editor |
| `docs/server/` | The VPS, the homepage, the accounts and the administration |
| `docs/technik/` | Unreal, the iPad build, the terrain pipeline and the assets |
| `docs/releases/` | One document for each release |
| `docs/wiki/` | The developer wiki |
| `docs/archiv/` | Documents that a later decision replaced |
