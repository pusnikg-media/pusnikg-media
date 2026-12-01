# PusnikCreations Kurzvideos Dezember (Higgsfield)

Stand 01.12.2026. Regeln stammen aus Stevens Auftrag vom 01.12. (das ursprünglich genannte Doc fehlte im Repo).

## Regeln
- Posting YT + IG + FB: Make-Szenario 8875951 (Team 3452752), Tool `s8875951_pusnik_creations_poster_you_tube_instagram_face` oder `scenarios_run` mit `{video_url, yt_title, yt_description, ig_caption}`. Dauer ca. 85 s. Bei "Bad Gateway" nicht neu starten, erst `executions_list` prüfen.
- Video vorher unter 5 MB: 720p, AAC 96k 48 kHz, loudnorm -14 LUFS, faststart.
- `video_url` öffentlich: Higgsfield `media_upload` → curl PUT → `media_confirm` → cloudfront-URL.
- TikTok manuell: MP4 per curl laden → SendUserFile (attach, proactive) → Anleitung + Caption im Codeblock → PushNotification.
- Pro Post eine geplante Aufgabe (`run_once_at`), alle 12:31 Europe/Berlin.
- Captions: Englisch, Hook erste Zeile. YouTube-Ende "Made with Higgsfield (higgsfield.ai)". Instagram-Ende "Made with @higgsfield.ai · @higgsfield.creators". TikTok "Made with Higgsfield", genau 5 Hashtags inkl. #higgsfield, KI-Label an.

## Ergebnisse

| Datum 12:31 | Video | Modell | Hook | Aufgabe |
|---|---|---|---|---|
| 10.12. | Free Fall | Seedance 2.0 fast, 15 s, 720p | POV: you fell out of the sky | `trig_01HiMgACWK68VkLFu56HNWSy` |
| 11.12. | Origami Storm | Kling 4.0 Flash, 15 s, 720p | 1,000 paper cranes. One wish. | `trig_019U5VPevNaamr6dGJejVJns` |
| 12.12. | Domino City | Kling 4.0 Flash, 15 s, 720p | One push. Whole city. | `trig_01GM6AX9k7TDCq2kzksoJ87L` |

Startbilder: nano_banana_pro, 2K, 9:16 (je 1 Versuch, kein Neu). Musik: elevenlabs_music_v2_5, 15 s instrumental (je 1 Versuch). Alle Videos ein durchgehender Shot, keine Verlängerung nötig. Ton: nur eigene Musik (Kling-Eigenton ersetzt).

### URLs (öffentlich)
- Free Fall: https://d2ol7oe51mr4n9.cloudfront.net/user_3LvaW9j23xidpA4NcopthsccEuT/0ae2c970-a7f9-4919-835a-12885f1a5988.mp4 (4,2 MB, ca. -13,9 LUFS)
- Origami Storm: https://d2ol7oe51mr4n9.cloudfront.net/user_3LvaW9j23xidpA4NcopthsccEuT/1c07150a-7d4d-47b2-9a16-a9532c6ff31e.mp4 (3,3 MB, ca. -14,2 LUFS)
- Domino City: https://d2ol7oe51mr4n9.cloudfront.net/user_3LvaW9j23xidpA4NcopthsccEuT/098e9fd7-a34a-4d2c-934a-93160609becd.mp4 (3,6 MB, ca. -14,2 LUFS)

### Captions

**Free Fall**
- yt_title: `POV: you fell out of the sky ☁️`
- yt_description:
```
POV: you fell out of the sky ☁️ Through golden clouds, past floating islands, all the way into a hidden lagoon. Would you jump?

All videos are AI-generated.

#aivideo #pov #freefall #aiart #shorts

Made with Higgsfield (higgsfield.ai)
```
- ig_caption:
```
POV: you fell out of the sky ☁️ Golden clouds, floating islands, one hidden lagoon.

Would you jump? 👇

#aivideo #aiart #pov #freefall #fantasyart #floatingislands #dreamworld #aigenerated #cinematic #pusnikcreations

Made with @higgsfield.ai · @higgsfield.creators
```
- TikTok:
```
POV: you fell out of the sky ☁️ Would you jump? Made with Higgsfield #aivideo #pov #freefall #fantasyart #higgsfield
```

**Origami Storm**
- yt_title: `1,000 paper cranes. One wish. 🕊️`
- yt_description:
```
1,000 paper cranes. One wish. Watch them fold into a giant paper dragon at sunset. What would you wish for?

All videos are AI-generated.

#aivideo #origami #papercrane #aiart #shorts

Made with Higgsfield (higgsfield.ai)
```
- ig_caption:
```
1,000 paper cranes. One wish. 🕊️ Wait for the dragon…

What would you wish for? 👇

#aivideo #aiart #origami #papercranes #dragon #fantasyart #sunset #aigenerated #cinematic #pusnikcreations

Made with @higgsfield.ai · @higgsfield.creators
```
- TikTok:
```
1,000 paper cranes. One wish. 🕊️ Wait for the dragon… Made with Higgsfield #aivideo #origami #papercranes #dragon #higgsfield
```

**Domino City**
- yt_title: `One push. Whole city. 🏙️`
- yt_description:
```
One push. Whole city. A tiny bird starts the chain… watch where it stops. Wait for the cat 🐱

All videos are AI-generated.

#aivideo #dominoeffect #toycity #aiart #shorts

Made with Higgsfield (higgsfield.ai)
```
- ig_caption:
```
One push. Whole city. 🏙️ Wait for the cat at the end 🐱

Would you have pushed? 👇

#aivideo #aiart #dominoeffect #toycity #satisfying #cute #pastel #aigenerated #cinematic #pusnikcreations

Made with @higgsfield.ai · @higgsfield.creators
```
- TikTok:
```
One push. Whole city. 🏙️ Wait for the cat at the end 🐱 Made with Higgsfield #aivideo #dominoeffect #toycity #satisfying #higgsfield
```

### Credits
Start 2482,36 → Ende 2387,32 = **95,04 Credits** (Videos 37,5 + 22,5 + 22,5 = 82,5; Rest Bilder + Musik). Budget 110 eingehalten.

### Instagram-Caption `@higgsfield.creators` in bestehenden Posts
- Geändert: KIP EP2 (`trig_01TrBf71ZUxjEYow7Vb4YSyT`), EP3 (`trig_01Ft4eYJbjcAZd5eDApR74a7`), EP4 (`trig_0126x3uAETC6nW6wfHmUWgvd`).
- Nicht änderbar von dieser Session: Lantern Courier (`trig_01SbqknpXX9uHwyCe9y6mzkb`, gehört einer anderen Session). Neuer IG-Text dafür: `One girl. One lantern. One storm. 🏮 Every storm needs a courier. Made with @higgsfield.ai · @higgsfield.creators`
- Offen/geprüft nicht: KIP EP1 (`trig_01Anc9sWgQxyYJXWTdmQQrjv`, nicht im Auftrag), Deep Water (nicht gefunden).

### Technik-Hinweise
- Higgsfield-Download/Upload-Hosts (`d8j0ntlcm91z4.cloudfront.net`, `upload.higgsfield.ai`) sind in der Umgebung `pusnikg-media` freigegeben (Default-Umgebung blockt sie).
- Die Post-Aufgaben sind an diese Session gebunden (`create_trigger` kann hier keine Connectoren und kein Modell setzen; nur so haben sie Make/Higgsfield-Zugriff).
