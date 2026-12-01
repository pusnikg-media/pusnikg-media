# Streamhouse LA – Stand (29.11.2026, aktualisiert nach Freigabe)

**FREIGABE ERTEILT (Steven, 29.11.):** Alle 10 Entwürfe sind für TikTok + Instagram in vidIQ EINGEPLANT (Slots siehe Tabelle, nicht zurücknehmbar, auch die 4 Clips ohne Namen). YouTube: Gratisplan = 3 Uploads/Tag → pimp, london, respect sind fertig eingeplant, die anderen 7 YouTube-Ziele gehen ab 30.11. 09:00 Berlin tageweise raus (Reminder + Agent). Postplan-Einträge sind angelegt (Einreichen-Issue folgt).

Auftrag von Steven (29.11.): Aus den Folgen der Reality-Show „Streamhouse LA“ (CWETV) laufend Kampagnen-Clips für Content Rewards auf **Pusnik IRL**. Das Projekt-Doc `claude/streamhouse-kampagne.md` liegt NICHT im Repo – es gilt die Kurzfassung aus dem Auftrag (jetzt in `plan/streamhouse.json`).

## Was läuft
| Baustein | Stand |
|---|---|
| **Proxys** (Action `streamhouse-proxy`) | Dropbox-ZIP 44,46 GB (nur Stream, keine Range-Requests) → ein Durchlauf, 1080p-Segmente à 14 min als Release-Assets `streamhouse-proxy` (`plan/streamhouse_proxys.json`). EP3 (4 Segmente), EP2 (5) und EP1 sind fertig kodiert (Lauf dauerte ca. 1 h 40 min). Lange Videos nie im Repo. |
| **Neue Folge** (Action `streamhouse-watch`) | alle 3 h HEAD auf die ZIP (Größe 44.462.105.331 B = Baseline). Ändert sich die Größe → `plan/streamhouse_dropbox.json` `neu: true` + Proxy-Lauf nur für die neue Folge. |
| **Clips** (Clipfabrik v8, neues Feld `cta`) | 10 Clips aus EP3 gerendert (`clipjobs/sh3-000…003`), QA-Bilder + Untertitel geprüft. |
| **Vorbilder** (Reflab-Gruppe `streamhouse`) | `refs/streamhouse/report.json` (17 Clips, @cweplug, @cwedailyplug, @loveislandusa, @realitytvclips6, @katiebk91, @nickviall); läuft wöchentlich Mo 03:23 UTC mit. Erkenntnisse in `plan/streamhouse.json` → `reflab_erkenntnisse`/`formate` übernommen. |
| **Analyse** | `claude/streamhouse-analyse.md` (Top-Clip, Top/Flop 5, 3 Regeln). |
| **Agent** | Clipping-Agent (`trig_015qi8bkxadQcVD1dcgDpAtY`, 12:47) hat einen Streamhouse-Block (→ `plan/prompts/streamhouse-agent.md`) und arbeitet ab „AGENT-ÜBERNAHME: JA“ (siehe unten). |

## Clips (EP3) – 10 Entwürfe in vidIQ (IG + TikTok + YouTube), NICHTS veröffentlicht/eingeplant
Vorgeschlagene Slots (Berlin, ab Di 1.12.; 2/Tag, 4 h Abstand, nie 18:00, vor 19:30). Alle Entwürfe tragen nur `publishAt` als Plan. Format A = weißer Titelkasten + Untertitel + CTA; B = Meme (ohne Kasten). Status je Clip in `plan/streamhouse_drafts.json` (nur „geprueft“ darf bei Freigabe raus).
| Slot | Clip | Fmt | Titel im Bild | Status / Tags |
|---|---|---|---|---|
| Di 1.12. 15:00 | sh3-000/A_pimp | A | JoJo's Pimp Skit Has Her Questioning Her CRUSH 😭 | Entwurf; @flyestmanonearth (im Ton) |
| Di 1.12. 19:00 | sh3-000/B_london | B | "Don't you hear my UK accent?" 😭 | Entwurf |
| Mi 2.12. 15:00 | sh3-000/A_respect | A | She'd Rather Fight For RESPECT Than Over A Man 😳 | **wartet auf Namen** (Sprecherin unbekannt) |
| Mi 2.12. 19:00 | sh3-002/B_drawers | B | When your "best verse" is a list of underwear needs 😭 | Entwurf |
| Do 3.12. 15:00 | sh3-002/A_sky1 | A | Noel Says DJ SkyHigh Baby Got PISSED Over One Extra Take 😳 | Entwurf; @bignoel_official (Einblendung), @djskyhighbaby (im Ton) |
| Do 3.12. 19:00 | sh3-003/B_chatgpt | B | 5 min to write a verse, ChatGPT is down 😭 | Entwurf; @bignoel_official (Einblendung im Clip) |
| Fr 4.12. 15:00 | sh3-000/A_follow | A | Who Followed Who FIRST On Instagram?! 😳 | **wartet auf Namen** (3 Personen unbekannt) |
| Fr 4.12. 19:00 | sh3-001/A_5k | A | Everybody Thinks They're Taking Home The $5K 💰 | **wartet auf Namen** (Mann rote Mütze + Frau unbekannt) |
| Sa 5.12. 15:00 | sh3-003/A_winner | A | K Shiday WINS The Best Verse Challenge 🏆 | Entwurf; @kshiday (im Ton) |
| Sa 5.12. 19:00 | sh3-002/A_sky2 | A | She Won't Let The Studio Rules Slide 😤 | **wartet auf Namen** (vermutlich DJ SkyHigh Baby, nicht verifiziert) |
Verworfen: sh3-001/A_sign (Untertitel unlesbar, falsche Angabe) – Entwurf in vidIQ ungenutzt lassen.
Folge: Die Quelldatei heißt „STREAM HOUSE LA EP3 MASTERver2.mp4“ (4K, 54 min). Ob Folge 3 schon draußen ist (soll Mo 30.11. 18:00 US erscheinen), ist unbekannt → frühester Post Di 1.12. 15:00; Stevens erster Check: „Ist Folge 3 draußen?“ (5 Clips nennen „Episode 3 out now / full episode 3“). Kommt Folge 4 (Dropbox-Größe ändert sich), gilt für neue Clips die neue Folge; ob die EP3-Entwürfe dann noch rausgehen, entscheidet Steven.
Zensur: Schimpfwörter in Untertiteln per `fix` (f*ck, sh*t, b*tch); Clips mit dem N-Wort wurden NICHT gewählt.

## Was Steven von Hand tun muss
1. **Bio ändern + 24 h Aufwärmen** bestätigen → dann im Chat „Streamhouse frei“ schreiben (ich trage „Streamhouse: FREI“ in `plan/team_state.md` ein; erst dann wird veröffentlicht).
2. Die 4 Clips „wartet auf Namen“ benennen (wer spricht/ist zu sehen) und die übrigen Entwürfe kurz prüfen – dann setze ich den Status auf „geprueft“. Gesichter ordne ich nicht per Software zu.
3. Pro veröffentlichtem Clip: IG-Story mit Link https://www.cwenetwork.com/buy?campaign=motionclipping, TikTok-Story mit QR https://drive.google.com/file/d/1rY8qEjLsF-hlztbKBRWSedyR660EHePh/view, dann bei Content Rewards einreichen (30 Min) und im Issue „Einreichen“ abhaken.

## Offen / Annahmen
- Folgen-Nummern aus den Dateinamen (EP1–EP3, Segmente `sh-ep<N>-<nnn>.mp4`).
- Kein Gesichts-/Namens-Abgleich per Software: Tags nur, wenn im Ton genannt oder als Einblendung sichtbar; sonst nicht getaggt.
- Die Proxys/ZIP-Quelle liegen als öffentliche Release-Assets im öffentlichen Repo (jeder mit Link kann die 1080p-Folgen laden). Auf Wunsch Repo/Release privat stellen – dann braucht die Clipfabrik einen Token.
- Kampagnen-Beitritt in Content Rewards ist Stevens Sache (`plan/kampagnen.json` `joined` nach Auftrag eingetragen).
- Postplan-Slots und Einreichen-Issue erst ab Veröffentlichung (sonst Wächter-Alarm „nicht live“).

Entwurfs-IDs: `plan/streamhouse_drafts.json` (11 vidIQ-Entwürfe mit postId).

AGENT-ÜBERNAHME: NEIN (Steven hat den Streamhouse-Block am 01.12.2026 aus dem Clipping-Agent entfernen lassen und die Aufgabe gestoppt)
