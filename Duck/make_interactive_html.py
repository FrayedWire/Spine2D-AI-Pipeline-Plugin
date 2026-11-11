import json
import base64
import os

with open('export/duck.json') as f:
    skel_json = f.read()

with open('export/duck.atlas') as f:
    atlas_text = f.read()

with open('export/duck.png', 'rb') as f:
    atlas_png_b64 = base64.b64encode(f.read()).decode('ascii')

skel_b64 = base64.b64encode(skel_json.encode('utf-8')).decode('ascii')
atlas_b64 = base64.b64encode(atlas_text.encode('utf-8')).decode('ascii')

html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Duck Running for Life - Spine 2D Skeletal Animation</title>

<!-- Official Spine Web Player -->
<script src="https://unpkg.com/@esotericsoftware/spine-player@4.2.*/dist/iife/spine-player.js"></script>
<link rel="stylesheet" href="https://unpkg.com/@esotericsoftware/spine-player@4.2.*/dist/spine-player.css">

<style>
  :root {{
    --bg-dark: #0a0c10;
    --card-bg: #161b22;
    --border-color: #30363d;
    --accent: #f0883e;
    --accent-red: #ff5555;
    --accent-blue: #58a6ff;
    --text-primary: #f0f6fc;
    --text-secondary: #8b949e;
  }}

  * {{ margin: 0; padding: 0; box-sizing: border-box; }}

  body {{
    background-color: var(--bg-dark);
    color: var(--text-primary);
    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif;
    display: flex;
    flex-direction: column;
    align-items: center;
    min-height: 100vh;
    padding: 24px 16px 48px;
  }}

  header {{
    text-align: center;
    max-width: 900px;
    margin-bottom: 24px;
  }}

  .badge {{
    display: inline-block;
    background: linear-gradient(135deg, #ff453a, #ff9f0a);
    color: white;
    font-size: 0.75rem;
    font-weight: 700;
    padding: 4px 12px;
    border-radius: 20px;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    margin-bottom: 10px;
  }}

  h1 {{
    font-size: 2.1rem;
    font-weight: 800;
    color: #ffffff;
    margin-bottom: 8px;
    letter-spacing: -0.02em;
  }}

  p.subtitle {{
    color: var(--text-secondary);
    font-size: 1.05rem;
  }}

  .main-wrapper {{
    display: flex;
    flex-direction: column;
    align-items: center;
    width: 100%;
    max-width: 960px;
    gap: 20px;
  }}

  .player-box {{
    width: 100%;
    height: 580px;
    background: var(--card-bg);
    border: 1px solid var(--border-color);
    border-radius: 16px;
    overflow: hidden;
    box-shadow: 0 16px 48px rgba(0, 0, 0, 0.6);
    position: relative;
  }}

  #player-container {{
    width: 100%;
    height: 100%;
  }}

  .controls-bar {{
    display: flex;
    flex-wrap: wrap;
    gap: 12px;
    justify-content: center;
    background: var(--card-bg);
    border: 1px solid var(--border-color);
    border-radius: 12px;
    padding: 12px 18px;
    width: 100%;
  }}

  .btn {{
    background: #21262d;
    color: var(--text-primary);
    border: 1px solid var(--border-color);
    padding: 8px 16px;
    border-radius: 8px;
    font-size: 0.9rem;
    font-weight: 600;
    cursor: pointer;
    transition: all 0.2s ease;
    display: flex;
    align-items: center;
    gap: 6px;
  }}

  .btn:hover {{
    background: #30363d;
    border-color: #8b949e;
  }}

  .btn.active {{
    background: var(--accent);
    color: #000;
    border-color: var(--accent);
    box-shadow: 0 0 14px rgba(240, 136, 62, 0.4);
  }}

  .specs-grid {{
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
    gap: 14px;
    width: 100%;
    margin-top: 10px;
  }}

  .spec-card {{
    background: var(--card-bg);
    border: 1px solid var(--border-color);
    border-radius: 10px;
    padding: 14px 18px;
  }}

  .spec-title {{
    font-size: 0.75rem;
    text-transform: uppercase;
    color: var(--text-secondary);
    font-weight: 700;
    letter-spacing: 0.05em;
    margin-bottom: 4px;
  }}

  .spec-val {{
    font-size: 1.15rem;
    font-weight: 700;
    color: #ffffff;
  }}

  .features-list {{
    width: 100%;
    background: var(--card-bg);
    border: 1px solid var(--border-color);
    border-radius: 12px;
    padding: 20px 24px;
    margin-top: 10px;
  }}

  .features-list h3 {{
    font-size: 1.1rem;
    margin-bottom: 12px;
    color: var(--accent);
  }}

  .features-list ul {{
    list-style: none;
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
    gap: 10px;
  }}

  .features-list li {{
    font-size: 0.9rem;
    color: var(--text-primary);
    display: flex;
    align-items: flex-start;
    gap: 8px;
  }}

  .features-list li::before {{
    content: "⚡";
    font-size: 0.9rem;
  }}
</style>
</head>
<body>

<header>
  <div class="badge">Spine 4.2 2D Skeletal Animation</div>
  <h1>🦆 Duck Running for Its Life!</h1>
  <p class="subtitle">Complete skeletal rig with popping stalk eyes, wide screaming beak, windmilling legs, and slipstream flutter</p>
</header>

<div class="main-wrapper">
  <div class="controls-bar">
    <button class="btn active" onclick="setAnim('run_for_life')">🔥 Run for Life (0.4s Loop)</button>
    <button class="btn" onclick="setAnim('scream_panic')">😱 Scream Panic (In Place)</button>
    <button class="btn" onclick="setAnim('fast_run')">🏃 Fast Sprint (0.5s Loop)</button>
    <button class="btn" onclick="setAnim('idle_pant')">😮‍💨 Idle Pant (Exhausted)</button>
  </div>

  <div class="player-box">
    <div id="player-container"></div>
  </div>

  <div class="specs-grid">
    <div class="spec-card">
      <div class="spec-title">Rig Complexity</div>
      <div class="spec-val">17 Bones • 15 Slots</div>
    </div>
    <div class="spec-card">
      <div class="spec-title">Animation Loop</div>
      <div class="spec-val">0.40s Seamless (150 BPM)</div>
    </div>
    <div class="spec-card">
      <div class="spec-title">Texture Atlas</div>
      <div class="spec-val">512 × 256 RGBA (16 Parts)</div>
    </div>
    <div class="spec-card">
      <div class="spec-title">Compatibility</div>
      <div class="spec-val">Spine 4.2 • Unity • Godot</div>
    </div>
  </div>

  <div class="features-list">
    <h3>Key Animation Principles & Techniques</h3>
    <ul>
      <li><strong>Popping Eye Stalks:</strong> Optical stalks extend and wobble with delayed secondary inertial bounce.</li>
      <li><strong>Screaming Vibrato:</strong> Open beak trembles at high frequency (16 Hz) while scaling vertically in terror.</li>
      <li><strong>Windmilling Legs:</strong> 180° out-of-phase cycle with high-knee drive and flicking webbed foot push-off.</li>
      <li><strong>Slipstream Feathers:</strong> Trailing loose feathers flutter and undulate in the wake behind the duck.</li>
      <li><strong>Propeller Flap:</strong> Wings whip furiously in opposing phases with secondary flex scaling.</li>
      <li><strong>Dynamic Ground Shadow:</strong> Contracts during leaps and expands upon landing impact.</li>
    </ul>
  </div>
</div>

<script>
  let activePlayer = null;

  function initPlayer(animName) {{
    const container = document.getElementById("player-container");
    container.innerHTML = "";
    
    activePlayer = new spine.SpinePlayer("player-container", {{
      skeleton: "duck.json",
      atlas: "duck.atlas",
      animation: animName,
      backgroundColor: "#161b22",
      showControls: true,
      premultipliedAlpha: false,
      rawDataURIs: {{
        "duck.json": "data:application/json;base64,{skel_b64}",
        "duck.atlas": "data:application/octet-stream;base64,{atlas_b64}",
        "duck.png": "data:image/png;base64,{atlas_png_b64}"
      }},
      success: function(player) {{
        console.log("Spine player loaded animation:", animName);
      }},
      error: function(player, err) {{
        console.error("Spine player error:", err);
      }}
    }});
  }}

  function setAnim(name) {{
    document.querySelectorAll(".btn").forEach(b => b.classList.remove("active"));
    const target = Array.from(document.querySelectorAll(".btn")).find(b => b.getAttribute("onclick").includes(name));
    if (target) target.classList.add("active");

    if (activePlayer && activePlayer.animationState) {{
      activePlayer.animationState.setAnimation(0, name, true);
    }} else {{
      initPlayer(name);
    }}
  }}

  window.addEventListener("DOMContentLoaded", () => {{
    initPlayer("run_for_life");
  }});
</script>

</body>
</html>
"""

with open('export/interactive_preview.html', 'w', encoding='utf-8') as f:
    f.write(html_content)

print("Saved export/interactive_preview.html")

