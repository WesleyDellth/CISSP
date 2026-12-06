# Malee cow-cat theme (Xiaozhi, zhengchen-cam, 320x240)

Settings for **Xiaozhi AI Customization → Step 2: Theme Design**.

## Wake Word Config
Preset Wake Word, then pick one (e.g. Jarvis or 你好小智).

## Font Config
- Custom Fonts, then upload `MaleeThai-Regular.ttf`. If a size is asked, use **20 px**.
- Hide Subtitle: **off** (so you can see Malee's replies).
- The font is Mali (Thai and English, a rounded and friendly style) plus the Chinese characters the
  firmware uses for its status words (待命, 聆听中 ...), so nothing shows as empty boxes.
- The board can't stack two Thai marks above one letter (for example the ่ in ที่), so they may overlap.
  That's a limit of the display library, not of the font.

## Emoji Collection
- Custom Emoji Pack. Keep max width **160** and max height **120**.
- Upload the files in `emoji/` in number order. They match the slots left to right:
  01 Neutral, 02 Happy, 03 Laughing, 04 Funny, 05 Sad, 06 Angry, 07 Crying, 08 Loving,
  09 Embarrassed, 10 Surprised, 11 Shocked, 12 Thinking, 13 Winking, 14 Cool, 15 Relaxed,
  16 Delicious, 17 Kissy, 18 Confident, 19 Sleepy, 20 Silly, 21 Confused.
- Each face is 112x112 with a transparent background. Only Neutral is required, but upload all 21.

## Chat Background
| Mode | Type | Image | Text color |
|---|---|---|---|
| Light | Image Background | `bg_light_320x240.png` | `#2B2B33` |
| Dark  | Image Background | `bg_dark_320x240.png`  | `#FFFFFF` |

If you'd rather use plain colours: Light `#FFF8EC` with text `#2B2B33`, Dark `#121C3C` with text `#FFFFFF`.

`theme_preview.png` shows roughly how it looks on the screen.

Fonts: Mali and Noto Sans SC, both under the SIL Open Font License 1.1.
