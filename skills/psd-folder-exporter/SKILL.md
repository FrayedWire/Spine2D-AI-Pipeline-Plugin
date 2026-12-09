---
name: psd-folder-exporter
description: Extracts visible layers from an Adobe Photoshop (.psd) file into nested folders mirroring the PSD group hierarchy, and generates an assembled reference.png for 2D rigging. Use whenever the user wants to unpack, slice, extract, import, or export layers or folders from a PSD file (including "psd-importer" or "psd-folder-exporter").
---

# PSD Folder Exporter (PSD Importer)

Extracts all visible layers from a `.psd` file into trimmed transparent PNGs while preserving the exact Photoshop group-to-folder hierarchy under `<output_dir>/parts/`, and outputs a full composited `reference.png` at `<output_dir>/reference.png`.

## 1. Prerequisites Check

Before running the exporter for the first time in an environment, verify that `psd-tools` and `Pillow` are installed:

```bash
python -c "import psd_tools, PIL" 2>/dev/null || pip install "psd-tools[composite]" Pillow
```
*(Use `python3` on macOS/Linux if `python` is not mapped to Python 3.)*

## 2. Run the Exporter

Run `export_psd_tree.py` located alongside this `SKILL.md`:

```bash
python <path-to-skill>/export_psd_tree.py "<input.psd>" "<output_dir>"
```

### Output Structure
```text
<output_dir>/
├── reference.png          # Full composited character reference image
└── parts/                 # Nested folders mirroring PSD layer groups
    ├── Head/
    │   ├── eyes.png
    │   └── face.png
    └── Body/
        └── torso.png
```

Once extracted, `<output_dir>/parts/` and `<output_dir>/reference.png` can be passed directly into the `spine-animation` skill for skeletal rigging and animation.
