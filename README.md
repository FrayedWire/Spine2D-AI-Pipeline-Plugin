# Spine2D-AI-Pipeline-Plugin

A lightweight, cross-platform agent skill plugin for **2D PSD layer extraction** (`psd-folder-exporter` / `psd-importer`) and **Spine 2D skeletal rigging & animation** (`spine-animation`), complete with a **one-command interactive CLI installer** that works across **Antigravity**, **Claude Code**, **OpenAI Codex**, **Cursor**, and **Gemini CLI**.

---

## One-Command Installation

> **Prerequisites:** Node.js `>= 20` and Python `>= 3.10`.

### While the Repository is Private (Development Phase)
Team members with GitHub access (via SSH key, Git Credential Manager, or `gh auth login`) can run a single command:

```bash
# HTTPS (uses Git Credential Manager / gh auth)
npx --yes github:Debadri-Redapple/Spine2D-AI-Pipeline-Plugin

# Or via SSH
npx --yes git+ssh://git@github.com/Debadri-Redapple/Spine2D-AI-Pipeline-Plugin.git
```

### Once the Repository is Public
Anyone can run either the `npx` command above **or** the OS one-liner (which also guides you to install Node.js if missing):

```powershell
# Windows (PowerShell)
irm https://raw.githubusercontent.com/Debadri-Redapple/Spine2D-AI-Pipeline-Plugin/main/install.ps1 | iex
```

```bash
# macOS / Linux
curl -fsSL https://raw.githubusercontent.com/Debadri-Redapple/Spine2D-AI-Pipeline-Plugin/main/install.sh | bash
```

### Local Clone (Alternative)
```bash
git clone https://github.com/Debadri-Redapple/Spine2D-AI-Pipeline-Plugin.git
cd Spine2D-AI-Pipeline-Plugin
./install.ps1   # Windows (or ./install.sh on macOS/Linux)
```

---

## What the Interactive Installer Asks

The CLI detects your OS (`Windows`, `macOS`, or `Linux`), Python, and Git setup, then guides you through:
1. **Your AI coding tool(s):** `Antigravity`, `Claude Code`, `OpenAI Codex`, `Cursor`, `Gemini CLI`, or a custom path.
2. **Scope:** **Global** (all projects) or **Current workspace**.
3. **Install mode** *(local clone)*: **Copy** or **Symlink/Junction**.
4. **Python dependencies:** Automatically installs `requirements.txt` (`psd-tools[composite]`, `Pillow`, `opencv-python`, `numpy`, `google-generativeai`).

---

## Updating & Diagnostics

```bash
# Pull/fetch latest bundle and refresh all installed targets
npx --yes github:Debadri-Redapple/Spine2D-AI-Pipeline-Plugin update

# Check OS, Python packages, and installed skill/plugin paths
npx --yes github:Debadri-Redapple/Spine2D-AI-Pipeline-Plugin doctor

# Non-interactive / scripted install
npx --yes github:Debadri-Redapple/Spine2D-AI-Pipeline-Plugin install --tools antigravity,claude-code --scope global --with-python --yes
```

---

## Included Skills

| Skill | Triggers / Purpose |
| :--- | :--- |
| `psd-folder-exporter` | Unpacks visible layers from `.psd` files into nested PNG folders + `reference.png` (triggers on `psd-importer`, `psd-folder-exporter`, or PSD extraction requests). |
| `spine-animation` | Lean bundle of [GenielabsOpenSource/spine-animation-ai](https://github.com/GenielabsOpenSource/spine-animation-ai) (`SKILL.md`, `scripts/`, `references/` — no heavy demo media). |

---

## Syncing Upstream `spine-animation-ai`

This repository keeps `skills/spine-animation/` lean by excluding `demo/`, `.github/`, and `reskin-app/`.

* **Manual sync:**
  ```bash
  npm run sync-skill
  # or
  node bin/cli.js sync
  ```
* **Automatic sync:** [`.github/workflows/sync-spine-skill.yml`](.github/workflows/sync-spine-skill.yml) runs every Monday at 06:00 UTC (and via manual **workflow_dispatch**) to pull upstream changes and commit them if anything changed.
