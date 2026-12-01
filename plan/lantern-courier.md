# Lantern Courier – Stil-Notiz (für „Last Delivery“)

Stand 01.12.2026. Film 24,3 s, 1080x1920, 25 fps. NICHT gepostet (Termin 09.12.).
Master: Higgsfield-Medien `4ed3a46b-f4d4-4acc-a977-79f8d3bcd014`
https://d2ol7oe51mr4n9.cloudfront.net/user_3LvaW9j23xidpA4NcopthsccEuT/4ed3a46b-f4d4-4acc-a977-79f8d3bcd014.mp4
Drive: Ordner „PusnikCreations“ angelegt, Upload scheitert (Connector-Limit ~3 MB pro Aufruf, Film = 17,5 MB) → von Hand ablegen.

## Kosten (Credits)
Guthaben vorher 2569,16 → nachher 2482,36 = **86,8** verbraucht (Budget 120).
4 Bilder je 2 · S1 Kling 4.0 Flash 7,5 · S2 Seedance 2.5 (720p, 6 s) 42 · S3 Seedance 2.0 fast 12,5 · S4 Seedance 2.0 fast 15 · Musik ElevenLabs Music v2 (28 s) 1,6. Kein Neuversuch nötig.

## Was am Look funktioniert hat
- Prompt-Anhang „stylized 3D animation, hand-painted textures, painterly brushstroke, bold rim light, teal and amber, cinematic lighting“ hielt den Look über alle 5 Bilder und 4 Clips stabil. Teal-Sturm gegen amberfarbene Laterne = starker Kontrast, liest sich auch klein am Handy.
- Die Laterne als einzige Lichtquelle trägt die Story; jede Szene hat dadurch einen klaren Bildmittelpunkt.
- Figur-Referenz (nano_banana_pro 2K, 9:16) als `image_references` in jedem Startbild: Gesicht, Schal, Tasche blieben konsistent.
- Letztes Frame (ffmpeg `-sseof -0.15`) → nächster Startframe: Schnitte S1→S2→S3 sind nahtlos. Hartschnitt reicht, kein Überblenden nötig.
- Weißblende (1 weißes Frame + je 1 Fade à 0,04 s) versteckt den Ortswechsel S3→S4 unauffällig.
- Start-+Endbild bei Seedance 2.0 fast (S4) sicherte die Richtung: Clip landet exakt im Leuchtturm-Weitbild.

## Was nicht / nur mit Einschränkung
- Kleidung driftet: Mantel dunkelblau → in S1/S2 grau-beige (Kling Flash). Beim nächsten Mal „dark-blue raincoat“ in JEDEM Video-Prompt wiederholen.
- Leuchtturm in S1 ist beleuchtet, obwohl „dark“ verlangt (Bildmodell). Für Last Delivery: „unlit“ + Negativ-Hinweis oder Lampe später einschalten.
- S1-Endframe ist ein Gesichts-Nahbild (Kamera läuft rückwärts, Figur kommt auf sie zu). Brief wollte kein Ranzoomen → bei „Kamera rückwärts vor der Figur“ Distanz im Prompt festschreiben („wide shot, full body“).
- „Sitzt erschöpft und lächelt“ in S4 wurde im Clip kaum sichtbar (Figur klein im Raum). Weniger Handlung pro 6 s.
- Flüstern: Seedance erzeugt Sprache, aber Wind übertönt sie; Untertitel-Timing per Sprachband-RMS (300–3400 Hz) geschätzt, nicht per Whisper geprüft.
- S4 mit „Kamera zieht aus dem Raum heraus“: Übergang innen→außen ist ein Bildsprung, kein echter Kamerafahrt. Funktioniert, weil das Endbild vorgegeben war.

## Modelle
- **Seedance 2.5** (`omni_reference`, `start_image` + Referenz): bester Clip (Sprung, Zeitlupe, Blitze, Laterne bleibt in der Hand, Landung mit Rolle). 42 Credits/6 s – für Hero-Shots, nicht für alles. Rechenzeit lang (~5+ Min). Start-/Endbild geht NUR in Modus `omni_reference`.
- **Seedance 2.0 fast**: Preis/Leistung top (2,5–2,6 Cr/s), gut für Ruhe-/Dialogszenen, Start+Endbild ok, Ton brauchbar. Nur 480/720p.
- **Kling 4.0 Flash** (`image-to-video`, 720p): 1,5 Cr/s, schnell, Bewegung und Regen überzeugend; hat Audio. Mantelfarbe driftet.
- **nano_banana_pro**: 2 Cr/Bild, 2K, Referenz wird gut übernommen.
- **ElevenLabs Music v2** (instrumental, 28 s): 1,6 Cr; folgt der Struktur grob (treibend → ruhig → Swell → Ausklang). Timing der Abschnitte im Schnitt prüfen.
- Meiden: `mirelo_text_to_audio`, `sonilo_music` (nur Game-Pipeline).

## Ton / Schnitt
- Mix: Clip-Ton (Seedance/Kling) + Musik per sidechaincompress geduckt + leises Pink-Noise-Bett (Regen/Wind), loudnorm I=-14 → gemessen -13,3 LUFS, LRA 5.
- `pipeline/creations/build_lantern.py` (SPEC oben anpassen, Montserrat Bold nötig: Variable-TTF von jsdelivr/google-fonts + `fontTools.varLib.instancer wght=700`). Vorlage `pipeline/kip/build_ep4.py` gibt es im Repo nicht.
- drawtext mehrzeilig: `text_align=center` setzen, sonst linksbündig. Zeilen kurz halten (≤ 24 Zeichen bei 74 px).
- Länge 24,3 s: 22 s Clips + 2 s Standbild am Ende für den Schlusstext.

## Texte (Englisch, nicht gepostet)
YouTube-Titel:
If this light dies, the whole town goes dark 🏮 Made with Higgsfield

Instagram:
One girl. One lantern. One storm. 🏮 Every storm needs a courier. Made with Higgsfield

TikTok (5 Hashtags):
If this light dies, the whole town goes dark. 🏮 Made with Higgsfield #aianimation #animatedshort #cinematic #storytime #lanterncourier

Kommentar-Köder:
Would you have kept running, or turned back? 🏮
