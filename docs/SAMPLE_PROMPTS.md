# Sample Prompts

Copy-pasteable prompt templates for running the **`psd-folder-exporter`** and **`spine-animation`** skills across Antigravity, Claude Code, Codex, Cursor, or Gemini CLI.

---

## 1. Two-Stage PSD Export & Descriptive Spine Animation

Use this prompt when starting from a layered `.psd` character file and a written rig/animation specification.

```text
PSD_FILE_PATH = "/path/to/character.psd"
OUTPUT_DIRECTORY = "/path/to/output_folder"

Execute a two-stage Spine 2D asset extraction and rigging pipeline using the `psd-folder-exporter` and `spine-animation` skills based on the paths defined above and the animation requirements at the end of this prompt.

### 1. Stage 1 — PSD Folder-Wise Export (`psd-folder-exporter`)
1. Use the `psd-folder-exporter` skill (`export_psd_tree.py`) to unpack `$PSD_FILE_PATH` into `$OUTPUT_DIRECTORY`.
2. **Export All Layers (Enabled & Disabled):** Ensure every layer and group inside `$PSD_FILE_PATH` is exported regardless of whether its Photoshop visibility is enabled or disabled.
3. Save all extracted layers as trimmed transparent RGBA `.png` files inside `$OUTPUT_DIRECTORY/parts/`, preserving the exact Photoshop group hierarchy as nested subfolders.
4. Generate `$OUTPUT_DIRECTORY/reference.png` using only the default visible layers of `$PSD_FILE_PATH` so the reference silhouette remains clean without overlapping hidden variants.
5. Report the extracted folder tree and total `.png` count before starting Stage 2.

### 2. Stage 2 — Auto-Rigging & Spine Animation (`spine-animation`)
1. Inspect the nested folder structure in `$OUTPUT_DIRECTORY/parts/` to understand bone groupings, slots, and hidden variant layers. Because `position_parts.py` and `make_atlas.py` expect a flat directory of PNGs, create a temporary flattened staging folder `$OUTPUT_DIRECTORY/parts_flat/` using unique group-prefixed filenames (e.g. `Head__eyes.png`) before running those scripts.
2. Run SIFT + RANSAC auto-positioning (`position_parts.py`) and pairwise occlusion Z-order sorting on the default visible parts against `$OUTPUT_DIRECTORY/reference.png`. For any disabled/hidden variant layers that are absent from `reference.png`, align their placement and pivot to their corresponding visible slot/bone rather than letting template fallback place them arbitrarily.
3. Construct an accurate Spine 4.2 bone hierarchy, skin/attachment slots (including disabled variant layers as alternate attachments or skins), and parent-child pivot placements matching Section 3 below.
4. Build every animation listed in Section 3 below using `build_spine_json.py` (or the Spine 4.2 JSON schema in `references/spine-json-spec.md`), applying anticipation, follow-through, and overlapping action across bone chains, and ensuring all looping animations return seamlessly to their Frame `0.0` transforms.
5. Save all final Spine deliverables inside `$OUTPUT_DIRECTORY/spine_export/`:
   - `skeleton.json` (valid Spine 4.2 JSON)
   - `skeleton.atlas` and packed spritesheet `.png`
   - Interactive HTML5 Spine Web Player preview (`preview.html` via `generate_spine_player.py`) and an HTML layout/pivot inspection preview if pivot tuning is needed

---

### 3. Character, Rig & Animation Requirements
[PASTE YOUR FULL CHARACTER, HIERARCHY, AND ANIMATION REQUIREMENTS HERE]
```

---

## 2. PSD Export & Rigging with Video Motion Reference

Use this prompt when starting from a layered `.psd` character file and using an `.mp4` / `.mov` clip as the **animation reference** (to drive the timing and joint motion of the generated Spine rig).

*(Tip: If you already generated `spine_export/skeleton.json` in an earlier run and only want to add another animation from a video, skip Stages 1–2 and point Stage 4 directly at your existing `skeleton.json`.)*

```text
PSD_FILE_PATH = "/path/to/character.psd"
VIDEO_PATH = "/path/to/reference_clip.mp4"
OUTPUT_DIRECTORY = "/path/to/output_folder"
ANIMATION_NAME = "custom_attack"
IS_LOOP = false   # Set to true for idle/walk/run cycles

Execute a full Spine 2D pipeline using the `psd-folder-exporter` and `spine-animation` skills: extract the character layers from `$PSD_FILE_PATH`, rig the character, extract motion timing and joint angles from `$VIDEO_PATH`, and export the animated Spine deliverables inside `$OUTPUT_DIRECTORY/spine_export/`.

### Stage 1 — PSD Folder-Wise Export (`psd-folder-exporter`)
1. Use the `psd-folder-exporter` skill (`export_psd_tree.py`) to unpack `$PSD_FILE_PATH` into `$OUTPUT_DIRECTORY`.
2. **Export All Layers (Enabled & Disabled):** Ensure every layer and group inside `$PSD_FILE_PATH` is exported regardless of whether its Photoshop visibility is enabled or disabled.
3. Save all extracted layers as trimmed transparent RGBA `.png` files inside `$OUTPUT_DIRECTORY/parts/`, preserving the exact Photoshop group hierarchy as nested subfolders, and generate `$OUTPUT_DIRECTORY/reference.png` from default visible layers only.

### Stage 2 — Auto-Rigging & Setup Pose (`spine-animation`)
1. Inspect `$OUTPUT_DIRECTORY/parts/` to determine bone groupings, slots, and any hidden variant layers, then create a flattened staging folder `$OUTPUT_DIRECTORY/parts_flat/` using unique group-prefixed filenames (e.g. `Head__eyes.png`) for `position_parts.py` and `make_atlas.py`.
2. Run SIFT + RANSAC auto-positioning (`position_parts.py`) and pairwise occlusion Z-order sorting against `$OUTPUT_DIRECTORY/reference.png` (aligning any hidden variant layers to their matching visible slot/bone).
3. Construct the Spine 4.2 bone hierarchy, slots/skins, and packed texture atlas (`skeleton.atlas` + spritesheet `.png`) inside `$OUTPUT_DIRECTORY/spine_export/`.

### Stage 3 — Extract Timing & Joint Angles from Reference Video
1. Inspect `$VIDEO_PATH` using Python (`opencv-python`). Read its native FPS, total frame count, and duration, and identify/trim the active motion window.
2. **If the subject in the video is human/bipedal:**
   - Use `mediapipe` Pose (`pip install mediapipe` if missing) to extract 2D landmark coordinates across all active frames.
   - Calculate **delta angles relative to Frame 0** (neutral pose) for hip/pelvis translation (`dx`, `dy`), torso lean, head counter-rotation, upper/lower arms, and upper/lower legs.
   - Filter the dense per-frame curve down to **key extreme poses** (start, anticipation/windup, peak action, overshoot/follow-through, and settle) using angular velocity peaks and zero-crossings so the Spine timeline remains clean and editable.
3. **If the subject is an animal, non-humanoid, or MediaPipe detection confidence is low:**
   - Sample 8–12 evenly spaced and high-motion frames into a single timestamped grid image (`motion_strip.png`) with exact `time` in seconds printed on each frame.
   - Visually inspect `motion_strip.png` to measure the exact phase timestamps and bone rotation deltas.

### Stage 4 — Retarget Motion onto Spine Rig & Preview
1. Map the extracted video angle deltas onto the corresponding Spine bones in `$OUTPUT_DIRECTORY/spine_export/skeleton.json` (converting video Y-down coordinates to Spine's Y-up coordinate system and applying natural follow-through offsets on child/head/tail/cape bones).
2. Write the keyframes under `"animations": { "$ANIMATION_NAME": ... }` using valid **Spine 4.2** timeline format (`"value"` for `rotate`, `"curve": [cx1, cy1, cx2, cy2]` placed on the outgoing keyframe of each segment, e.g. `[0.25, 0, 0.75, 1]` for smooth transitions or sharper curves for impacts).
3. If `IS_LOOP` is `true`, ensure the final keyframe transforms match Frame `0.0` seamlessly.
4. Generate the interactive HTML5 Spine Web Player preview (`$OUTPUT_DIRECTORY/spine_export/preview.html` via `generate_spine_player.py`) and output a concise summary table of the extracted keyframe timestamps and bone rotation/translation deltas applied.
```
