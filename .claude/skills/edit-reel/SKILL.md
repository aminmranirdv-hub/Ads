---
name: edit-reel
description: Edit a talking-head video (Google Drive link, file path or upload) into a finished vertical reel - cut pauses and repeats, add timed subtitles, badges, picture scenes, stock clips, light music and a cover. Use whenever the user gives a video and asks to edit it, add pictures, subtitles or captions, or make it "like the last one".
---

# Edit a reel cheaply

The scripts do the heavy work. Read only what they print, write one `edit.json`, look at one check sheet. Do not rewrite the scripts or view extra frames unless something is wrong.

`S` = this skill's folder. `W` = a new folder in the scratchpad.

## 1. Prepare (one command, run in the background)
`bash $S/scripts/prep.sh "<drive link or file>" $W`

It downloads the video, makes `sheet.jpg`, transcribes in short pieces and prints `transcript.txt` with source times.
- Drive says "not public": ask the user to set **Anyone with the link: Viewer**, then to restrict it again once downloaded.
- Never give the speech model a hint prompt: it repeats the hint instead of the speech.
- Unclear passage: `$S/scripts/py $S/scripts/transcribe.py $W --range 56-70 --lang fr`. For darija, decoding as `fr` often shows the meaning. Do this only for unclear ranges.

## 2. Write `$W/edit.json`
Times are SOURCE seconds; the builder converts them. Copy the shape of `$S/example.json`.
- `cuts`: repeats and hesitations. Pauses are removed automatically.
- `captions`: `[start, end, "text"]`, 2 lines at most (`\n`), about 38 characters a line.
- `visuals` (must not overlap):
  - `badge`: short text above the head. `**word**` highlights. `"blue": true` for key messages.
  - `label`: full-screen stock clip (`clip`) with one big word. For lists of things.
  - `scene`: full-screen card with the speaker in a circle: `title`, `sub`, then any of `image` (+ `crop_top`, `height`), `rows` `[icon, title, sub, "on"|"yellow"|""]`, `big`, `note`. Repeat a scene with the same title and one more row to reveal steps one at a time.
- Keep the final under 3:00. Put the promise and deadline in the first 5 seconds. Reveal steps one by one, never all at once.
- Only use pictures of what the speaker mentions.

Pictures: `node $S/scripts/shot.js <url> $W/img/name.png` for official pages (removes cookie banners). Stock clips: the vidIQ b-roll tool, portrait, 1 credit each; download the 1080x1920 MP4 to `$W/br/`.

## 3. Build
`$S/scripts/py $S/scripts/build.py $W` (background; a few minutes). Add `--until 25` for a quick test of the first 25 source seconds.

Gives `final.mp4`, `cover.jpg`, `check.jpg` (one frame per visual) and prints duration and loudness. Look at `check.jpg` once: missing pictures, text over the face, cut-off text. Fix `edit.json` and rebuild.

## 4. Deliver
Send `final.mp4` and `cover.jpg`, plus a caption to paste. List:
- subtitles based on unclear audio, with FINAL video times
- any claim checked and found wrong. Check dates, prices and salaries on official pages first; never silently change what the speaker means
- anything that expires ("6 days left")

## Rules
- Subtitles and on-screen text: standard Arabic, unless the user asks for another language. Speech may be darija or French.
- Never publish without a clear yes for that video and those accounts.
- Never commit the user's videos or photos to the repository.
- No paid generation unless asked.
