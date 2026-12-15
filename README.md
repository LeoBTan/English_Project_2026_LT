# The Last Green — A Day in Novus

An interactive adaptation of the short story *The Last Green*.

You walk Ethan Clarke through one continuous day in Novus — a walled city in 2087 where an AI assistant named Atlas schedules every hour, the advertisements explain why nothing is wrong, and the land beyond the wall has been quietly spent to keep the lights on.

There is no map and no menu of areas. The city is one continuous perspective street. You walk it, and the story happens where you stand. The central plaza sits at the heart of the city, the transit district thins toward the edge, and the wall is a long walk beyond it.

---

## Open it

Double-click **`index.html`**. That is the whole experience — one self-contained file with all artwork and code inside. It runs offline, with no installation and no internet connection.

Click **Enter silent**. The experience is fully silent by design.

### How long it takes

About five minutes for the main path, longer if you exhaust Atlas's answers or read the archive.

### Controls

| Action | Keyboard / mouse | Touch |
|---|---|---|
| Walk | `W` / `S` to move forward / back (or `←` / `→`), or click the street | On-screen arrows |
| Interact | `E`, `Enter` or `Space` when the prompt appears | Tap the prompt |
| Move to the current objective | **Walk there** in the directive card | Same |
| Ask Atlas | The **Ask Atlas** button, or a suggested prompt | Same |
| Close a panel | `Esc`, the ✕, or click outside | Tap outside |
| Read the archive | Unlocks after the final choice | Same |
| Return to title | Home icon in the top bar, or the button in the epilogue/archive | Same |

The **Walk there** button is deliberately a complete alternative to the movement keys: every location can be reached and every scene completed without using the arrow keys.

---

## The day, in short

1. **Residential 7C** — morning. Atlas has already arranged the day. A leaf is growing through the pavement.
2. **Civic Academy** — the official version of history plays on the facade screen. You can raise your hand.
3. **The outer wall** — a sealed maintenance conduit. Hold the control to break the seal.
4. **Beyond the wall** — cooling towers, cracked earth, and the archive projection of the same valley in 1975.
5. **Central Plaza** — the crowd, the speech, and the point where Ethan's body gives out.
6. **Civic Medical** — Voss's offer, and a choice the story leaves open.
7. **The archive** — the full short story, the theme, the literary devices, and the design notes.

The city is alive in daylight: trains run the elevated guideway, cars pass and turn back before the wall, the mounted screens play moving content, and solid pedestrians and crowds walk with visible strides — never in the empty wall approach or the wasteland. When the gathering begins, traffic stops and the plaza screens carry Ethan's assembly; the city's reply flips them to an official notice. The street is a perspective volume rather than a backdrop: near buildings have side walls, roof planes and framed windows, furniture and lamps stand on the pavements, and Ethan walks the left pavement at the same scale as the crowd, with the camera centred on him. The world changes as you learn: a vine grows where the leaf was found, the Academy projects the lost valley above its own lesson, the compliance index falls, the advertising ticker begins to glitch into truths, the light shifts from morning to afternoon to golden hour, and the wasteland introduces a colour the city does not have.

---

## How it meets the brief

**Represents the story** — Every major beat is playable: the leaf, Atlas's evasions, the sanitised lesson, the blocked maps, the wall, the data centres, the comparison with the old valley, the plaza speech, the collapse, and Voss's offer. The complete original text sits in the archive.

**Engages the audience** — The audience does not click through a summary. They walk a city, interrogate a free-text AI, choose which question to ask in class, physically hold a control to break a seal, drag the present aside to reveal the past, and decide what Ethan does with the offer. Every action produces a field record, and the records change what Atlas is willing to say.

**Communicates a message** — The central theme is stated plainly in the archive: *new technologies cannot coexist with environmental sustainability; the environment should not be traded for AI or other tech.* The game makes the argument physically: the city is comfortable, the wasteland is the receipt, and the interface itself — a compliance meter that falls as you learn — dramatises the social cost of seeing it.

**Uses media techniques** — The city is a depth-sorted 3D-perspective scene drawn and animated in Canvas 2D — extruded buildings, angled media panels with perspective-warped text, an elevated guideway and trains, passing cars, pedestrians and crowds, street furniture, clouds, light and weather — with a handful of photographic images for the leaf, the 1975/now comparison and the exterior. The experience is fully silent. The interface is diegetic: advertising signs, a civic lens, a directive card, a compliance index. Dialogue happens in place, over the street, instead of on a separate page.

**Functions effectively** — Single file, offline, no dependencies. Keyboard-complete, with a "walk there" alternative to movement; focus-managed overlays; reduced-motion support; described images; one accessible name per control. Lighthouse (Chromium) reports **100 accessibility / 100 best practices** on the title and street views. The only SEO note is the missing `robots.txt` under `file://`, which does not apply to a standalone file.

---

## The archive

Four tabs, written to be useful for the reflection component:

- **The story** — the complete short story, unchanged.
- **Theme & world** — the central theme, the real-world connection (MIT News, 2025, on generative AI's water and cooling footprint), Ethan's arc, the setting, mood and tone, and the dystopian characteristics with quotations.
- **Devices & plot** — irony, foreshadowing, juxtaposition, symbolism, dramatic irony, and the five-beat plot structure.
- **Design notes** — why one continuous street, why the world changes, why the actions mirror the story, access, and sources.

The real-world article referenced throughout:  
<https://news.mit.edu/2025/explained-generative-ai-environmental-impact-0117>

---

## Editing it

`index.html` is the finished build. The editable source is in `_source/`:

```
_source/
  site.html          the real HTML/CSS/JS, with image placeholders
  build.py           inlines the images and writes ../index.html
  assets/opt/*.jpg   the five embedded photos
```

Edit `_source/site.html`, then run:

```bash
python3 _source/build.py
```

That regenerates `index.html`. The `__IMG_*__` placeholders in the stylesheet are replaced with base64 JPEG data.

### Where things live in `site.html`

- **Dialogue and scenes** — search for `async function leafScene`, `academyScene`, `gateScene`, `startGathering`.
- **Atlas's answers** — the `replyFor()` function.
- **The city** — section 16c. `City` holds the renderer; `City.build()` lays out the blocks, screens, bridge, wall/gate and exterior; `City.draw()` draws the perspective scene each frame. World position maps to street depth as `state.heroX * 0.025`.
- **Endings** — the `ENDINGS` object.
- **Archive text** — search for `tab-theme`, `tab-device`, `tab-notes`.
- **Colours and type** — the custom properties at the top of `<style>`.

---

## Notes

- The city is rendered in code every frame as a perspective scene; five photographs (leaf, 1975 valley, present valley, exterior, plaza poster) are embedded in the file.
- Screens are angled media panels mounted on the side facades (not floating overlays), with their content warped to the screen plane. The plaza advert is a physical pylon and the civic hologram is projected from a pylon. Cars and pedestrians are sorted by depth so nobody stands on a roof or inside a wall.
- The experience is fully silent: there are no audio files and no audio playback.
- No external fonts, scripts, trackers or network requests. Everything works from a USB stick.