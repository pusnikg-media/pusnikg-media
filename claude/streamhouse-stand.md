# Streamhouse LA – Stand (29.11.2026)

Auftrag von Steven (29.11.): Aus den Folgen der Reality-Show „Streamhouse LA“ (CWETV) laufend Kampagnen-Clips für Content Rewards auf **Pusnik IRL**. Das Projekt-Doc `claude/streamhouse-kampagne.md` liegt NICHT im Repo – es gilt die Kurzfassung aus dem Auftrag (jetzt in `plan/streamhouse.json`).

## Was läuft
| Baustein | Stand |
|---|---|
| **Proxys** (Action `streamhouse-proxy`) | Dropbox-ZIP 44,46 GB (nur Stream, keine Range-Requests) → ein Durchlauf, 1080p-Segmente à 14 min als Release-Assets `streamhouse-proxy` (`plan/streamhouse_proxys.json`). EP3 (4 Segmente) fertig, EP2/EP1 werden nachgeliefert (Lauf geht ca. 4–5 h). Lange Videos nie im Repo. |
| **Neue Folge** (Action `streamhouse-watch`) | alle 3 h HEAD auf die ZIP (Größe 44.462.105.331 B = Baseline). Ändert sich die Größe → `plan/streamhouse_dropbox.json` `neu: true` + Proxy-Lauf nur für die neue Folge. |
| **Clips** (Clipfabrik v8, neues Feld `cta`) | 11 Clips aus EP3 gerendert/eingeplant (`clipjobs/sh3-000…003`), QA-Bilder angesehen. |
| **Vorbilder** (Reflab-Gruppe `streamhouse`) | `refs/streamhouse/report.json` (17 Clips, @cweplug, @cwedailyplug, @loveislandusa, @realitytvclips6, @katiebk91, @nickviall); läuft wöchentlich Mo 03:23 UTC mit. Erkenntnisse in `plan/streamhouse.json` → `reflab_erkenntnisse`/`formate` übernommen. |
| **Analyse** | `claude/streamhouse-analyse.md` (Top-Clip, Top/Flop 5, 3 Regeln). |
| **Agent** | Clipping-Agent (`trig_015qi8bkxadQcVD1dcgDpAtY`, 12:47) hat einen Streamhouse-Block (→ `plan/prompts/streamhouse-agent.md`) und arbeitet ab „AGENT-ÜBERNAHME: JA“ (siehe unten). |

## Clips (EP3) – Entwürfe in vidIQ, NICHT veröffentlicht
Vorgeschlagene Slots (Berlin, ab Di 1.12.; 2/Tag, 4 h Abstand, nie 18:00, vor 19:30; alle Entwürfe tragen `publishAt`, nichts ist eingeplant). Format A = weißer Titelkasten + Untertitel + CTA; B = Meme (mini).
| Slot | Clip | Fmt | Titel im Bild | Tags (Gesichter nicht sicher zuordenbar – Steven bitte prüfen) |
|---|---|---|---|---|
| Di 1.12. 15:00 | sh3-000/A_pimp | A | JoJo's Pimp Skit Has Her Questioning Her CRUSH 😭 | @flyestmanonearth (im Ton genannt) |
| Di 1.12. 19:00 | sh3-000/B_london | B | "From London" with an LA accent 😭 | – |
| Mi 2.12. 15:00 | sh3-000/A_respect | A | She'd Rather Fight For RESPECT Than Over A Man 😳 | – |
| Mi 2.12. 19:00 | sh3-002/B_drawers | B | When your "best verse" is a list of underwear needs 😭 | – |
| Do 3.12. 15:00 | sh3-002/A_sky1 | A | Noel Says DJ SkyHigh Baby Got PISSED Over One Extra Take 😳 | @bignoel_official (Einblendung im Bild), @djskyhighbaby (im Ton genannt) |
| Do 3.12. 19:00 | sh3-003/B_chatgpt | B | 5 min to write a verse, ChatGPT is down 😭 | – |
| Fr 4.12. 15:00 | sh3-000/A_follow | A | Who Followed Who FIRST On Instagram?! 😳 | – |
| Fr 4.12. 19:00 | sh3-001/A_5k | A | Everybody Thinks They're Taking Home The $5K 💰 | – |
| Sa 5.12. 15:00 | sh3-003/A_winner | A | K Shiday WINS The Best Verse Challenge 🏆 | @kshiday (im Ton genannt), @morgandwestbrooks (Host, nach Intro-Bild) |
| Sa 5.12. 19:00 | sh3-002/A_sky2 | A | DJ SkyHigh Baby Is NOT Letting The Studio Rules Slide 😤 | @djskyhighbaby |
| So 6.12. 15:00 | sh3-001/A_sign | A | Signing The CWE Wall Like A SUPERSTAR 😭 | – |
Hinweis Folge: EP3 = die Folge, die laut Regel Mo 30.11. 18:00 US (Di früh bei uns) erscheint, falls sie nicht schon draußen ist – deshalb frühester Post Di 1.12. 15:00. Kommt Folge 4 (Dropbox-Größe ändert sich), gilt für neue Clips die neue Folge; die EP3-Entwürfe bleiben gültig.
Zensur: Schimpfwörter in Untertiteln per `fix` (f*ck, sh*t, b*tch); Clips mit dem N-Wort wurden NICHT gewählt.

## Was Steven von Hand tun muss
1. **Bio ändern + 24 h Aufwärmen** bestätigen → dann im Chat „Streamhouse frei“ schreiben (ich trage „Streamhouse: FREI“ in `plan/team_state.md` ein; erst dann wird veröffentlicht).
2. Tags/Titel der Entwürfe kurz prüfen (Tabelle oben; Gesichter nicht sicher zuordenbar).
3. Pro veröffentlichtem Clip: IG-Story mit Link https://www.cwenetwork.com/buy?campaign=motionclipping, TikTok-Story mit QR https://drive.google.com/file/d/1rY8qEjLsF-hlztbKBRWSedyR660EHePh/view, dann bei Content Rewards einreichen (30 Min) und im Issue „Einreichen“ abhaken.

## Offen / Annahmen
- Folgen-Nummern aus den Dateinamen (EP1–EP3, Segmente `sh-ep<N>-<nnn>.mp4`).
- Kein Gesichts-/Namens-Abgleich per Software: Tags nur, wenn im Ton genannt oder als Einblendung sichtbar; sonst nicht getaggt.
- Kampagnen-Beitritt in Content Rewards ist Stevens Sache (`plan/kampagnen.json` `joined` nach Auftrag eingetragen).
- Postplan-Slots und Einreichen-Issue erst ab Veröffentlichung (sonst Wächter-Alarm „nicht live“).

Entwurfs-IDs: `plan/streamhouse_drafts.json` (11 vidIQ-Entwürfe mit postId).

AGENT-ÜBERNAHME: JA
