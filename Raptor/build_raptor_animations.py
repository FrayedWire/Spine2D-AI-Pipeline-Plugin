#!/usr/bin/env python3
"""
build_raptor_animations.py — Author and integrate the 'run' animation alongside 'walk'
for the Spine Raptor model, producing export assets and interactive preview.
"""

import os
import json
import math
import shutil

# Bezier curve presets
EASE = [0.25, 0.0, 0.75, 1.0]        # Standard ease in-out
EASE_IN = [0.42, 0.0, 1.0, 1.0]      # Accelerate from rest
EASE_OUT = [0.0, 0.0, 0.58, 1.0]     # Decelerate to rest
EASE_FAST = [0.4, 0.0, 0.2, 1.0]     # Snappy / dynamic
EASE_BOUNCE = [0.34, 1.56, 0.64, 1.0]# Overshoot

def kf(time, angle=None, x=None, y=None, scaleX=None, scaleY=None, curve=EASE):
    """Build keyframe dict with authoring shorthand."""
    frame = {"time": round(time, 4)}
    if angle is not None:
        frame["angle"] = round(angle, 2)
    if x is not None:
        frame["x"] = round(x, 2)
    if y is not None:
        frame["y"] = round(y, 2)
    if scaleX is not None:
        frame["x"] = round(scaleX, 4)
    if scaleY is not None:
        frame["y"] = round(scaleY, 4)
    if curve is not None:
        frame["curve"] = curve
    return frame

_TIMELINE_PROPERTIES = {
    "rotate": (("value", 0.0),),
    "translate": (("x", 0.0), ("y", 0.0)),
    "scale": (("x", 1.0), ("y", 1.0)),
    "shear": (("x", 0.0), ("y", 0.0)),
}

def convert_timeline(kind, frames):
    properties = _TIMELINE_PROPERTIES.get(kind)
    if not properties or len(frames) < 2:
        return

    if kind == "rotate":
        for kf_item in frames:
            if "angle" in kf_item:
                kf_item["value"] = kf_item.pop("angle")

    authored = [kf_item.pop("curve", None) for kf_item in frames]

    for i in range(len(frames) - 1):
        curve = authored[i + 1]
        if curve is None:
            continue
        if curve == "stepped":
            frames[i]["curve"] = "stepped"
            continue
        if not isinstance(curve, list) or len(curve) < 4:
            continue

        cx1, cy1, cx2, cy2 = curve[:4]
        time1, time2 = frames[i]["time"], frames[i + 1]["time"]
        span = time2 - time1

        absolute = []
        for name, default in properties:
            value1 = frames[i].get(name, default)
            value2 = frames[i + 1].get(name, default)
            delta = value2 - value1
            absolute += [
                round(time1 + span * cx1, 6), round(value1 + delta * cy1, 6),
                round(time1 + span * cx2, 6), round(value1 + delta * cy2, 6),
            ]
        frames[i]["curve"] = absolute


def convert_all_timelines(anim_dict):
    for timelines in anim_dict.get("bones", {}).values():
        for kind, frames in timelines.items():
            convert_timeline(kind, frames)


def build_run_animation():
    """
    Construct high-speed predatory sprint (run cycle) for the Spine Raptor.
    Duration: 0.60s (18 frames at 30 fps), perfectly loopable.
    """
    D = 0.6000
    H = D / 2.0  # 0.30s (half-period)
    
    bones = {}

    # ─────────────────────────────────────────────────────────────────────────
    # 1. FEET TARGETS & LEGS (IK DRIVERS)
    # ─────────────────────────────────────────────────────────────────────────
    # front-foot-target: Plants at t=0, drives backward to push off at t=0.20,
    # tucks knee and swings forward at t=0.38, strikes ground at t=0.55.
    bones["front-foot-target"] = {
        "translate": [
            kf(0.0000, x=480.0,  y=25.0,  curve=None),
            kf(0.1000, x=160.0,  y=25.0,  curve=EASE_IN),
            kf(0.2000, x=-240.0, y=30.0,  curve=EASE_FAST),
            kf(0.2700, x=-310.0, y=130.0, curve=EASE_OUT),
            kf(0.3800, x=-50.0,  y=270.0, curve=EASE_FAST),
            kf(0.4800, x=510.0,  y=130.0, curve=EASE_IN),
            kf(0.5500, x=495.0,  y=35.0,  curve=EASE_OUT),
            kf(D,      x=480.0,  y=25.0,  curve=EASE),
        ],
        "rotate": [
            kf(0.0000, angle=-55.0, curve=None),
            kf(0.1000, angle=-75.0, curve=EASE_IN),
            kf(0.2000, angle=-88.0, curve=EASE_FAST),
            kf(0.2700, angle=-95.0, curve=EASE),
            kf(0.3800, angle=-45.0, curve=EASE_FAST),
            kf(0.4800, angle=-25.0, curve=EASE_IN),
            kf(0.5500, angle=-50.0, curve=EASE_OUT),
            kf(D,      angle=-55.0, curve=EASE),
        ]
    }

    # back-foot-target: Exactly H = 0.30s out of phase with front-foot-target
    bones["back-foot-target"] = {
        "translate": [
            kf(0.0000, x=-50.0,  y=270.0, curve=None),
            kf(0.1800, x=510.0,  y=130.0, curve=EASE_IN),
            kf(0.2500, x=495.0,  y=35.0,  curve=EASE_OUT),
            kf(0.3000, x=480.0,  y=25.0,  curve=EASE),
            kf(0.4000, x=160.0,  y=25.0,  curve=EASE_IN),
            kf(0.5000, x=-240.0, y=30.0,  curve=EASE_FAST),
            kf(0.5700, x=-310.0, y=130.0, curve=EASE_OUT),
            kf(D,      x=-50.0,  y=270.0, curve=EASE_FAST),
        ],
        "rotate": [
            kf(0.0000, angle=-45.0, curve=None),
            kf(0.1800, angle=-25.0, curve=EASE_IN),
            kf(0.2500, angle=-50.0, curve=EASE_OUT),
            kf(0.3000, angle=-55.0, curve=EASE),
            kf(0.4000, angle=-75.0, curve=EASE_IN),
            kf(0.5000, angle=-88.0, curve=EASE_FAST),
            kf(0.5700, angle=-95.0, curve=EASE),
            kf(D,      angle=-45.0, curve=EASE_FAST),
        ]
    }

    # Leg Pole Targets (control knee orientation)
    bones["front-leg-target"] = {
        "translate": [
            kf(0.0000, x=-20.0, y=-5.0,   curve=None),
            kf(0.1500, x=-45.0, y=-60.0,  curve=EASE),
            kf(0.3000, x=-30.0, y=-25.0,  curve=EASE),
            kf(0.4500, x=-50.0, y=-110.0, curve=EASE_FAST),
            kf(D,      x=-20.0, y=-5.0,   curve=EASE),
        ]
    }
    bones["back-leg-target"] = {
        "translate": [
            kf(0.0000, x=-30.0, y=-25.0,  curve=None),
            kf(0.1500, x=-50.0, y=-110.0, curve=EASE_FAST),
            kf(0.3000, x=-20.0, y=-5.0,   curve=EASE),
            kf(0.4500, x=-45.0, y=-60.0,  curve=EASE),
            kf(D,      x=-30.0, y=-25.0,  curve=EASE),
        ],
        "rotate": [
            kf(0.0000, angle=2.0, curve=None),
            kf(D,      angle=2.0, curve=None),
        ]
    }

    # Additional foot/toe articulation
    bones["front-foot2"] = {
        "rotate": [
            kf(0.0000, angle=0.0,   curve=None),
            kf(0.1500, angle=-18.0, curve=EASE),
            kf(0.2500, angle=24.0,  curve=EASE_BOUNCE),
            kf(0.4500, angle=-10.0, curve=EASE),
            kf(D,      angle=0.0,   curve=EASE),
        ]
    }
    bones["front-foot3"] = {
        "rotate": [
            kf(0.0000, angle=0.0,   curve=None),
            kf(0.1500, angle=-15.0, curve=EASE),
            kf(0.2500, angle=20.0,  curve=EASE),
            kf(D,      angle=0.0,   curve=EASE),
        ]
    }
    bones["back-foot2"] = {
        "rotate": [
            kf(0.0000, angle=24.0,  curve=None),
            kf(0.1500, angle=-10.0, curve=EASE),
            kf(0.3000, angle=0.0,   curve=EASE),
            kf(0.4500, angle=-18.0, curve=EASE),
            kf(D,      angle=24.0,  curve=EASE_BOUNCE),
        ]
    }

    # ─────────────────────────────────────────────────────────────────────────
    # 2. HIP / PELVIS (POWER CORE & SPRINT BOUNCE)
    # ─────────────────────────────────────────────────────────────────────────
    # Aggressive forward tilt (-15° to -24°), powerful vertical bounce
    bones["hip"] = {
        "rotate": [
            kf(0.0000, angle=-18.5, curve=None),
            kf(0.0800, angle=-22.0, curve=EASE_FAST),
            kf(0.2200, angle=-14.0, curve=EASE_OUT),
            kf(0.3000, angle=-18.5, curve=EASE_IN),
            kf(0.3800, angle=-22.0, curve=EASE_FAST),
            kf(0.5200, angle=-14.0, curve=EASE_OUT),
            kf(D,      angle=-18.5, curve=EASE),
        ],
        "translate": [
            kf(0.0000, x=175.0, y=45.0,  curve=None),
            kf(0.0700, x=150.0, y=8.0,   curve=EASE_FAST), # impact cushion
            kf(0.2100, x=225.0, y=168.0, curve=EASE_OUT),  # launch apex!
            kf(0.3000, x=175.0, y=45.0,  curve=EASE_IN),
            kf(0.3700, x=150.0, y=8.0,   curve=EASE_FAST), # impact cushion
            kf(0.5100, x=225.0, y=168.0, curve=EASE_OUT),  # launch apex!
            kf(D,      x=175.0, y=45.0,  curve=EASE),
        ]
    }

    # ─────────────────────────────────────────────────────────────────────────
    # 3. SPINE, TORSO & SADDLE
    # ─────────────────────────────────────────────────────────────────────────
    bones["torso1"] = {
        "rotate": [
            kf(0.0000, angle=12.0, curve=None),
            kf(0.0800, angle=16.5, curve=EASE_FAST),
            kf(0.2200, angle=6.5,  curve=EASE_OUT),
            kf(0.3000, angle=12.0, curve=EASE_IN),
            kf(0.3800, angle=16.5, curve=EASE_FAST),
            kf(0.5200, angle=6.5,  curve=EASE_OUT),
            kf(D,      angle=12.0, curve=EASE),
        ]
    }
    bones["torso2"] = {
        "rotate": [
            kf(0.0000, angle=5.0,  curve=None),
            kf(0.1500, angle=-2.0, curve=EASE),
            kf(0.3000, angle=5.0,  curve=EASE),
            kf(0.4500, angle=-2.0, curve=EASE),
            kf(D,      angle=5.0,  curve=EASE),
        ],
        "translate": [
            kf(0.0000, x=0.0, y=0.0, curve=None),
            kf(0.1500, x=4.0, y=-2.0, curve=EASE),
            kf(0.3000, x=0.0, y=0.0, curve=EASE),
            kf(0.4500, x=4.0, y=-2.0, curve=EASE),
            kf(D,      x=0.0, y=0.0, curve=EASE),
        ]
    }
    bones["saddle"] = {
        "rotate": [
            kf(0.0000, angle=-3.0, curve=None),
            kf(0.1500, angle=4.0,  curve=EASE),
            kf(0.3000, angle=-3.0, curve=EASE),
            kf(0.4500, angle=4.0,  curve=EASE),
            kf(D,      angle=-3.0, curve=EASE),
        ],
        "translate": [
            kf(0.0000, x=0.0, y=0.0, curve=None),
            kf(0.1500, x=-2.0, y=3.0, curve=EASE),
            kf(0.3000, x=0.0, y=0.0, curve=EASE),
            kf(0.4500, x=-2.0, y=3.0, curve=EASE),
            kf(D,      x=0.0, y=0.0, curve=EASE),
        ]
    }
    bones["saddle-strap-back"] = {
        "rotate": [
            kf(0.0000, angle=6.0,  curve=None),
            kf(0.1500, angle=-6.0, curve=EASE),
            kf(0.3000, angle=6.0,  curve=EASE),
            kf(0.4500, angle=-6.0, curve=EASE),
            kf(D,      angle=6.0,  curve=EASE),
        ]
    }
    bones["saddle-strap-front"] = {
        "rotate": [
            kf(0.0000, angle=-5.0, curve=None),
            kf(0.1500, angle=5.0,  curve=EASE),
            kf(0.3000, angle=-5.0, curve=EASE),
            kf(0.4500, angle=5.0,  curve=EASE),
            kf(D,      angle=-5.0, curve=EASE),
        ]
    }
    bones["stirrup"] = {
        "rotate": [
            kf(0.0000, angle=-8.0, curve=None),
            kf(0.1500, angle=10.0, curve=EASE_FAST),
            kf(0.3000, angle=-8.0, curve=EASE_FAST),
            kf(0.4500, angle=10.0, curve=EASE_FAST),
            kf(D,      angle=-8.0, curve=EASE_FAST),
        ],
        "translate": [
            kf(0.0000, x=-4.0, y=2.0,  curve=None),
            kf(0.1500, x=6.0,  y=-3.0, curve=EASE),
            kf(0.3000, x=-4.0, y=2.0,  curve=EASE),
            kf(0.4500, x=6.0,  y=-3.0, curve=EASE),
            kf(D,      x=-4.0, y=2.0,  curve=EASE),
        ]
    }

    # ─────────────────────────────────────────────────────────────────────────
    # 4. NECK, HEAD & JAW (HUNGRY PREDATOR FOCUS)
    # ─────────────────────────────────────────────────────────────────────────
    bones["neck"] = {
        "rotate": [
            kf(0.0000, angle=-6.0, curve=None),
            kf(0.1500, angle=3.0,  curve=EASE),
            kf(0.3000, angle=-6.0, curve=EASE),
            kf(0.4500, angle=3.0,  curve=EASE),
            kf(D,      angle=-6.0, curve=EASE),
        ],
        "translate": [
            kf(0.0000, x=0.0, y=0.0, curve=None),
            kf(0.1500, x=5.0, y=-2.0, curve=EASE),
            kf(0.3000, x=0.0, y=0.0, curve=EASE),
            kf(0.4500, x=5.0, y=-2.0, curve=EASE),
            kf(D,      x=0.0, y=0.0, curve=EASE),
        ]
    }
    bones["head"] = {
        "rotate": [
            kf(0.0000, angle=18.0, curve=None),
            kf(0.1200, angle=6.0,  curve=EASE_FAST),
            kf(0.2400, angle=22.0, curve=EASE_OUT),
            kf(0.3000, angle=18.0, curve=EASE_IN),
            kf(0.4200, angle=6.0,  curve=EASE_FAST),
            kf(0.5400, angle=22.0, curve=EASE_OUT),
            kf(D,      angle=18.0, curve=EASE),
        ],
        "translate": [
            kf(0.0000, x=15.0, y=-18.0, curve=None),
            kf(0.1200, x=-5.0, y=-32.0, curve=EASE_FAST),
            kf(0.2400, x=32.0, y=-4.0,  curve=EASE_OUT),
            kf(0.3000, x=15.0, y=-18.0, curve=EASE_IN),
            kf(0.4200, x=-5.0, y=-32.0, curve=EASE_FAST),
            kf(0.5400, x=32.0, y=-4.0,  curve=EASE_OUT),
            kf(D,      x=15.0, y=-18.0, curve=EASE),
        ]
    }
    # Jaws open wide in an aggressive sprint roar / panting rhythm
    bones["jaw"] = {
        "rotate": [
            kf(0.0000, angle=-18.0, curve=None),
            kf(0.1200, angle=-34.0, curve=EASE_FAST), # wide snap open
            kf(0.2500, angle=-14.0, curve=EASE_OUT),
            kf(0.3000, angle=-18.0, curve=EASE_IN),
            kf(0.4200, angle=-34.0, curve=EASE_FAST),
            kf(0.5500, angle=-14.0, curve=EASE_OUT),
            kf(D,      angle=-18.0, curve=EASE),
        ],
        "translate": [
            kf(0.0000, x=0.0, y=2.0, curve=None),
            kf(0.1200, x=1.5, y=14.0, curve=EASE_FAST),
            kf(0.2500, x=-0.5, y=-2.0, curve=EASE_OUT),
            kf(0.3000, x=0.0, y=2.0, curve=EASE_IN),
            kf(0.4200, x=1.5, y=14.0, curve=EASE_FAST),
            kf(0.5500, x=-0.5, y=-2.0, curve=EASE_OUT),
            kf(D,      x=0.0, y=2.0, curve=EASE),
        ]
    }
    # Tongue flutters with inertia
    bones["tongue1"] = {
        "rotate": [
            kf(0.0000, angle=-8.0,  curve=None),
            kf(0.1500, angle=14.0,  curve=EASE_FAST),
            kf(0.3000, angle=-8.0,  curve=EASE_FAST),
            kf(0.4500, angle=14.0,  curve=EASE_FAST),
            kf(D,      angle=-8.0,  curve=EASE_FAST),
        ]
    }
    bones["tongue2"] = {
        "rotate": [
            kf(0.0000, angle=-10.0, curve=None),
            kf(0.1700, angle=18.0,  curve=EASE_FAST),
            kf(0.3000, angle=-10.0, curve=EASE_FAST),
            kf(0.4700, angle=18.0,  curve=EASE_FAST),
            kf(D,      angle=-10.0, curve=EASE_FAST),
        ]
    }
    bones["tongue3"] = {
        "rotate": [
            kf(0.0000, angle=-12.0, curve=None),
            kf(0.1900, angle=22.0,  curve=EASE_BOUNCE),
            kf(0.3000, angle=-12.0, curve=EASE_FAST),
            kf(0.4900, angle=22.0,  curve=EASE_BOUNCE),
            kf(D,      angle=-12.0, curve=EASE_FAST),
        ]
    }

    # ─────────────────────────────────────────────────────────────────────────
    # 5. RAPTOR FOREARMS (RAPID PUMPING MOTION)
    # ─────────────────────────────────────────────────────────────────────────
    bones["front-arm1"] = {
        "rotate": [
            kf(0.0000, angle=-24.0, curve=None),
            kf(0.1500, angle=18.0,  curve=EASE_FAST),
            kf(0.3000, angle=-24.0, curve=EASE_FAST),
            kf(0.4500, angle=18.0,  curve=EASE_FAST),
            kf(D,      angle=-24.0, curve=EASE_FAST),
        ],
        "translate": [
            kf(0.0000, x=0.0, y=0.0,  curve=None),
            kf(0.1500, x=6.0, y=-4.0, curve=EASE),
            kf(0.3000, x=0.0, y=0.0,  curve=EASE),
            kf(0.4500, x=6.0, y=-4.0, curve=EASE),
            kf(D,      x=0.0, y=0.0,  curve=EASE),
        ]
    }
    bones["front-arm2"] = {
        "rotate": [
            kf(0.0000, angle=15.0,  curve=None),
            kf(0.1500, angle=-25.0, curve=EASE_FAST),
            kf(0.3000, angle=15.0,  curve=EASE_FAST),
            kf(0.4500, angle=-25.0, curve=EASE_FAST),
            kf(D,      angle=15.0,  curve=EASE_FAST),
        ]
    }
    bones["front-hand"] = {
        "rotate": [
            kf(0.0000, angle=-10.0, curve=None),
            kf(0.1500, angle=20.0,  curve=EASE),
            kf(0.3000, angle=-10.0, curve=EASE),
            kf(0.4500, angle=20.0,  curve=EASE),
            kf(D,      angle=-10.0, curve=EASE),
        ]
    }
    # Back arm opposes front arm
    bones["back-arm1"] = {
        "rotate": [
            kf(0.0000, angle=18.0,  curve=None),
            kf(0.1500, angle=-24.0, curve=EASE_FAST),
            kf(0.3000, angle=18.0,  curve=EASE_FAST),
            kf(0.4500, angle=-24.0, curve=EASE_FAST),
            kf(D,      angle=18.0,  curve=EASE_FAST),
        ],
        "translate": [
            kf(0.0000, x=6.0, y=-4.0, curve=None),
            kf(0.1500, x=0.0, y=0.0,  curve=EASE),
            kf(0.3000, x=6.0, y=-4.0, curve=EASE),
            kf(0.4500, x=0.0, y=0.0,  curve=EASE),
            kf(D,      x=6.0, y=-4.0, curve=EASE),
        ]
    }
    bones["back-arm2"] = {
        "rotate": [
            kf(0.0000, angle=-25.0, curve=None),
            kf(0.1500, angle=15.0,  curve=EASE_FAST),
            kf(0.3000, angle=-25.0, curve=EASE_FAST),
            kf(0.4500, angle=15.0,  curve=EASE_FAST),
            kf(D,      angle=-25.0, curve=EASE_FAST),
        ]
    }
    bones["back-hand"] = {
        "rotate": [
            kf(0.0000, angle=20.0,  curve=None),
            kf(0.1500, angle=-10.0, curve=EASE),
            kf(0.3000, angle=20.0,  curve=EASE),
            kf(0.4500, angle=-10.0, curve=EASE),
            kf(D,      angle=20.0,  curve=EASE),
        ]
    }

    # ─────────────────────────────────────────────────────────────────────────
    # 6. TAIL WHIP (DYNAMIC COUNTER-BALANCE TRAVELING WAVE, 10 BONES)
    # ─────────────────────────────────────────────────────────────────────────
    # The tail is held aloft (upward bias) and undulates in a fast traveling sine wave.
    tail_amps = [8.0, 10.0, 13.0, 16.0, 20.0, 24.0, 28.0, 32.0, 36.0, 42.0]
    tail_phases = [0.00, 0.03, 0.06, 0.09, 0.12, 0.15, 0.18, 0.21, 0.24, 0.27]
    for idx in range(1, 11):
        bname = f"tail{idx}"
        amp = tail_amps[idx - 1]
        shift = tail_phases[idx - 1]
        
        # 4 keyframes per bone across period D=0.60s with phase delay
        t0 = 0.0
        t1 = round((0.15 + shift) % D, 4)
        t2 = round((0.30 + shift) % D, 4)
        t3 = round((0.45 + shift) % D, 4)
        
        # Generate smooth harmonic wave
        kfs_rot = []
        sample_times = [0.0, 0.10, 0.20, 0.30, 0.40, 0.50, D]
        for st in sample_times:
            theta = 2 * math.pi * ((st - shift) / (D / 2.0))
            # Upward bias so tail doesn't drag ground in sprint
            val = amp * math.sin(theta) + (4.0 if idx <= 3 else 1.0)
            kfs_rot.append(kf(st, angle=val, curve=EASE if st > 0 else None))
        
        bones[bname] = {"rotate": kfs_rot}
        
        if idx >= 5:
            # Subtle translate stretch/compression along tail
            tx_amp = idx * 2.5
            kfs_trans = []
            for st in [0.0, 0.15, 0.30, 0.45, D]:
                theta = 2 * math.pi * ((st - shift) / (D / 2.0))
                kfs_trans.append(kf(st, x=-abs(tx_amp * math.cos(theta)), y=tx_amp * 0.3 * math.sin(theta), curve=EASE if st > 0 else None))
            bones[bname]["translate"] = kfs_trans

    # ─────────────────────────────────────────────────────────────────────────
    # 7. RIDER (SPINEBOY) & HORNS / GRIP
    # ─────────────────────────────────────────────────────────────────────────
    # Rider crouches low, absorbing the violent sprint vibrations
    bones["spineboy-hip"] = {
        "translate": [
            kf(0.0000, x=65.0, y=-58.0, curve=None),
            kf(0.0800, x=80.0, y=-68.0, curve=EASE_FAST), # deep seat impact
            kf(0.2200, x=20.0, y=-38.0, curve=EASE_OUT),  # rise in launch
            kf(0.3000, x=65.0, y=-58.0, curve=EASE_IN),
            kf(0.3800, x=80.0, y=-68.0, curve=EASE_FAST),
            kf(0.5200, x=20.0, y=-38.0, curve=EASE_OUT),
            kf(D,      x=65.0, y=-58.0, curve=EASE),
        ]
    }
    bones["spineboy-torso"] = {
        "rotate": [
            kf(0.0000, angle=-12.0, curve=None), # hunched forward over tank
            kf(0.0800, angle=-6.0,  curve=EASE_FAST),
            kf(0.2200, angle=-18.0, curve=EASE_OUT),
            kf(0.3000, angle=-12.0, curve=EASE_IN),
            kf(0.3800, angle=-6.0,  curve=EASE_FAST),
            kf(0.5200, angle=-18.0, curve=EASE_OUT),
            kf(D,      angle=-12.0, curve=EASE),
        ]
    }
    bones["neck2"] = {
        "rotate": [
            kf(0.0000, angle=8.0,  curve=None),
            kf(0.1500, angle=-4.0, curve=EASE),
            kf(0.3000, angle=8.0,  curve=EASE),
            kf(0.4500, angle=-4.0, curve=EASE),
            kf(D,      angle=8.0,  curve=EASE),
        ]
    }
    bones["head2"] = {
        "rotate": [
            kf(0.0000, angle=6.0,  curve=None),
            kf(0.1500, angle=-2.0, curve=EASE),
            kf(0.3000, angle=6.0,  curve=EASE),
            kf(0.4500, angle=-2.0, curve=EASE),
            kf(D,      angle=6.0,  curve=EASE),
        ]
    }
    # Kid's Hair Whip (5 hair bones fluttering violently in high-speed slipstream)
    bones["bone"] = {
        "rotate": [
            kf(0.0000, angle=-35.0, curve=None),
            kf(0.1000, angle=-48.0, curve=EASE_FAST),
            kf(0.2000, angle=-25.0, curve=EASE_FAST),
            kf(0.3000, angle=-35.0, curve=EASE_FAST),
            kf(0.4000, angle=-48.0, curve=EASE_FAST),
            kf(0.5000, angle=-25.0, curve=EASE_FAST),
            kf(D,      angle=-35.0, curve=EASE_FAST),
        ]
    }
    bones["bone2"] = {
        "rotate": [
            kf(0.0000, angle=55.0, curve=None),
            kf(0.1200, angle=70.0, curve=EASE_FAST),
            kf(0.2200, angle=40.0, curve=EASE_FAST),
            kf(0.3000, angle=55.0, curve=EASE_FAST),
            kf(0.4200, angle=70.0, curve=EASE_FAST),
            kf(0.5200, angle=40.0, curve=EASE_FAST),
            kf(D,      angle=55.0, curve=EASE_FAST),
        ]
    }
    bones["bone3"] = {
        "rotate": [
            kf(0.0000, angle=-20.0, curve=None),
            kf(0.1100, angle=-35.0, curve=EASE_FAST),
            kf(0.2100, angle=-10.0, curve=EASE_FAST),
            kf(0.3000, angle=-20.0, curve=EASE_FAST),
            kf(0.4100, angle=-35.0, curve=EASE_FAST),
            kf(0.5100, angle=-10.0, curve=EASE_FAST),
            kf(D,      angle=-20.0, curve=EASE_FAST),
        ]
    }
    bones["bone4"] = {
        "rotate": [
            kf(0.0000, angle=45.0, curve=None),
            kf(0.1300, angle=62.0, curve=EASE_FAST),
            kf(0.2300, angle=32.0, curve=EASE_FAST),
            kf(0.3000, angle=45.0, curve=EASE_FAST),
            kf(0.4300, angle=62.0, curve=EASE_FAST),
            kf(0.5300, angle=32.0, curve=EASE_FAST),
            kf(D,      angle=45.0, curve=EASE_FAST),
        ]
    }
    bones["bone5"] = {
        "rotate": [
            kf(0.0000, angle=50.0, curve=None),
            kf(0.1400, angle=72.0, curve=EASE_FAST),
            kf(0.2400, angle=36.0, curve=EASE_FAST),
            kf(0.3000, angle=50.0, curve=EASE_FAST),
            kf(0.4400, angle=72.0, curve=EASE_FAST),
            kf(0.5400, angle=36.0, curve=EASE_FAST),
            kf(D,      angle=50.0, curve=EASE_FAST),
        ]
    }

    # Gun vibrating in hip holster
    bones["gun"] = {
        "rotate": [
            kf(0.0000, angle=0.0,   curve=None),
            kf(0.0800, angle=8.0,   curve=EASE_FAST),
            kf(0.2200, angle=-5.0,  curve=EASE_FAST),
            kf(0.3000, angle=0.0,   curve=EASE),
            kf(0.3800, angle=8.0,   curve=EASE_FAST),
            kf(0.5200, angle=-5.0,  curve=EASE_FAST),
            kf(D,      angle=0.0,   curve=EASE),
        ],
        "translate": [
            kf(0.0000, x=0.0, y=0.0, curve=None),
            kf(0.0800, x=-2.0, y=-4.0, curve=EASE_FAST),
            kf(0.2200, x=3.0, y=6.0, curve=EASE_FAST),
            kf(0.3000, x=0.0, y=0.0, curve=EASE),
            kf(0.3800, x=-2.0, y=-4.0, curve=EASE_FAST),
            kf(0.5200, x=3.0, y=6.0, curve=EASE_FAST),
            kf(D,      x=0.0, y=0.0, curve=EASE),
        ]
    }

    # Horn targets & IK handles
    bones["spineboy-front-arm-target"] = {
        "translate": [
            kf(0.0000, x=0.0, y=0.0, curve=None),
            kf(0.1500, x=-3.0, y=4.0, curve=EASE),
            kf(0.3000, x=0.0, y=0.0, curve=EASE),
            kf(0.4500, x=-3.0, y=4.0, curve=EASE),
            kf(D,      x=0.0, y=0.0, curve=EASE),
        ]
    }
    bones["horn-front"] = {
        "translate": [
            kf(0.0000, x=0.0, y=0.0, curve=None),
            kf(0.1500, x=2.0, y=-3.0, curve=EASE),
            kf(0.3000, x=0.0, y=0.0, curve=EASE),
            kf(0.4500, x=2.0, y=-3.0, curve=EASE),
            kf(D,      x=0.0, y=0.0, curve=EASE),
        ]
    }
    bones["horn-back"] = {
        "translate": [
            kf(0.0000, x=0.0, y=0.0, curve=None),
            kf(0.1500, x=2.0, y=-3.0, curve=EASE),
            kf(0.3000, x=0.0, y=0.0, curve=EASE),
            kf(0.4500, x=2.0, y=-3.0, curve=EASE),
            kf(D,      x=0.0, y=0.0, curve=EASE),
        ]
    }

    run_anim = {
        "bones": bones,
        "ik": {
            "back-leg-ik": [
                {"softness": 70.0, "bendPositive": False}
            ],
            "spineboy-back-arm-ik": [
                {"softness": 12.0, "stretch": True}
            ],
            "spineboy-front-arm-ik": [
                {"softness": 12.0, "stretch": True}
            ]
        },
        "slots": {
            "tail-shadow": {
                "rgba": [
                    {"time": 0.0000, "color": "ffffff88"},
                    {"time": 0.1500, "color": "ffffff55"},
                    {"time": 0.3000, "color": "ffffff88"},
                    {"time": 0.4500, "color": "ffffff55"},
                    {"time": D,      "color": "ffffff88"},
                ]
            }
        }
    }

    convert_all_timelines(run_anim)
    return run_anim


def main():
    print("=" * 60)
    print("Building Spine Raptor Export with Walk & Run Animations")
    print("=" * 60)

    # 1. Load reference skeleton
    src_json = "Raptor/reference_spine/raptor-pro.json"
    with open(src_json, "r") as f:
        data = json.load(f)

    # 2. Build and attach 'run' animation
    print("\n[1/4] Authoring 'run' animation (0.60s predatory sprint)...")
    run_anim = build_run_animation()
    data["animations"]["run"] = run_anim
    print(f"      'run' animated bones: {len(run_anim['bones'])}")
    print(f"      'run' animated IK: {len(run_anim['ik'])}")
    print(f"      'run' animated slots: {len(run_anim['slots'])}")

    # Ensure skeleton images path points to ./
    data["skeleton"]["images"] = "./"

    # 3. Create export directory
    export_dir = "Raptor/export"
    os.makedirs(export_dir, exist_ok=True)

    # Save raptor.json
    out_json = os.path.join(export_dir, "raptor.json")
    with open(out_json, "w") as f:
        json.dump(data, f, indent=2)
    print(f"\n[2/4] Saved updated skeleton to {out_json}")

    # Copy atlas and image
    src_atlas = "Raptor/reference_spine/raptor-pma.atlas"
    out_atlas = os.path.join(export_dir, "raptor.atlas")
    with open(src_atlas, "r") as f:
        atlas_text = f.read()
    # Update page filename header to raptor.png
    atlas_text = atlas_text.replace("raptor-pma.png", "raptor.png")
    with open(out_atlas, "w") as f:
        f.write(atlas_text)
    print(f"      Saved atlas to {out_atlas}")

    src_png = "Raptor/reference_spine/raptor-pma.png"
    out_png = os.path.join(export_dir, "raptor.png")
    shutil.copy2(src_png, out_png)
    print(f"      Saved texture page to {out_png}")

    # 4. Generate Interactive Spine Web Player Preview
    print("\n[3/4] Generating standalone interactive Spine Web Player preview...")
    import base64
    def b64_file(p):
        with open(p, "rb") as bf:
            return base64.b64encode(bf.read()).decode("ascii")

    skel_b64 = b64_file(out_json)
    atlas_b64 = b64_file(out_atlas)
    img_b64 = b64_file(out_png)

    html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Spine Animation Preview — Raptor with Rider</title>
<script src="https://unpkg.com/@esotericsoftware/spine-player@4.2.*/dist/iife/spine-player.js"></script>
<link rel="stylesheet" href="https://unpkg.com/@esotericsoftware/spine-player@4.2.*/dist/spine-player.css">
<style>
  * {{ margin: 0; padding: 0; box-sizing: border-box; }}
  body {{
    background: #0d1117;
    color: #e0e0e0;
    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif;
    display: flex;
    flex-direction: column;
    align-items: center;
    min-height: 100vh;
    padding: 24px 16px;
  }}
  header {{
    text-align: center;
    margin-bottom: 20px;
  }}
  h1 {{
    font-size: 1.8em;
    color: #f0f6fc;
    margin-bottom: 6px;
    letter-spacing: -0.02em;
  }}
  .subtitle {{
    font-size: 0.95em;
    color: #8b949e;
  }}
  .badge-container {{
    display: flex;
    gap: 8px;
    justify-content: center;
    margin-top: 10px;
  }}
  .badge {{
    background: #238636;
    color: #fff;
    font-size: 0.75em;
    padding: 3px 10px;
    border-radius: 12px;
    font-weight: 600;
    text-transform: uppercase;
  }}
  .badge.run {{
    background: #da3633;
  }}
  .badge.info {{
    background: #1f6feb;
  }}
  #player-card {{
    background: #161b22;
    border: 1px solid #30363d;
    border-radius: 12px;
    padding: 16px;
    box-shadow: 0 12px 40px rgba(0, 0, 0, 0.6);
    max-width: 95vw;
  }}
  #player-container {{
    width: 900px;
    height: 600px;
    max-width: 90vw;
    border-radius: 8px;
    overflow: hidden;
    background: #1c2128;
  }}
  .button-bar {{
    display: flex;
    gap: 10px;
    margin-top: 14px;
    justify-content: center;
    flex-wrap: wrap;
  }}
  .btn {{
    background: #21262d;
    color: #c9d1d9;
    border: 1px solid #30363d;
    padding: 8px 16px;
    border-radius: 6px;
    font-size: 0.9em;
    font-weight: 500;
    cursor: pointer;
    transition: all 0.2s ease;
  }}
  .btn:hover {{
    background: #30363d;
    border-color: #8b949e;
    color: #f0f6fc;
  }}
  .btn.active {{
    background: #1f6feb;
    border-color: #388bfd;
    color: #ffffff;
  }}
  .status-line {{
    margin-top: 12px;
    font-size: 0.85em;
    color: #8b949e;
    text-align: center;
  }}
  .info-grid {{
    margin-top: 24px;
    max-width: 900px;
    width: 90vw;
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
    gap: 16px;
  }}
  .info-card {{
    background: #161b22;
    border: 1px solid #30363d;
    border-radius: 8px;
    padding: 16px;
  }}
  .info-card h3 {{
    font-size: 1.05em;
    color: #58a6ff;
    margin-bottom: 8px;
  }}
  .info-card p, .info-card li {{
    font-size: 0.85em;
    color: #8b949e;
    line-height: 1.5;
  }}
  .info-card ul {{
    padding-left: 18px;
    margin-top: 6px;
  }}
</style>
</head>
<body>

<header>
  <h1>Raptor &amp; Rider — Spine 2D Animations</h1>
  <div class="subtitle">Official Spine 4.2 Rig &bull; Weighted Meshes &bull; 9 IK Solvers &bull; Multi-Track Animations</div>
  <div class="badge-container">
    <span class="badge">Walk (1.27s Loop)</span>
    <span class="badge run">Run (0.60s Sprint)</span>
    <span class="badge info">Interactive Web Player</span>
  </div>
</header>

<div id="player-card">
  <div id="player-container"></div>
  <div class="button-bar">
    <button class="btn" id="btn-walk" onclick="switchAnim('walk')">&x25B6; Walk</button>
    <button class="btn active" id="btn-run" onclick="switchAnim('run')">&#9889; Run (Sprint)</button>
    <button class="btn" id="btn-roar" onclick="switchAnim('roar')">&#129430; Roar</button>
    <button class="btn" id="btn-jump" onclick="switchAnim('jump')">&#10548; Jump</button>
    <button class="btn" id="btn-gun" onclick="switchAnim('gun-grab')">&#128299; Gun Grab</button>
  </div>
  <div class="status-line" id="status">Loading Spine Player...</div>
</div>

<div class="info-grid">
  <div class="info-card">
    <h3>&#129430; Raptor Locomotion</h3>
    <p><strong>Walk Cycle (1.27s):</strong> Grounded predatory stalk with rhythmic hip sway, digigrade leg stepping, sinusoidal 10-bone tail wave, and jaw breathing.</p>
    <p style="margin-top: 6px;"><strong>Run Cycle (0.60s):</strong> High-speed predatory sprint featuring airborne flight phase, forward torso lean, long aggressive stride, high knee tuck, and aerodynamic tail counter-balance.</p>
  </div>
  <div class="info-card">
    <h3>&#128102; Mounted Kid Rider</h3>
    <p><strong>Saddle &amp; Horns:</strong> Rider is seated in the saddle with feet anchored in stirrups via two leg IK constraints, and hands locked onto the raptor's horns via two arm IK constraints.</p>
    <p style="margin-top: 6px;"><strong>Hair Slipstream:</strong> 5 hair bones whip backward in the rushing wind with phase-delayed harmonic oscillation.</p>
  </div>
  <div class="info-card">
    <h3>&#128295; Rig Specifications</h3>
    <ul>
      <li><strong>Bones:</strong> 76 bones (tail, spine, digigrade legs, arms, horns, rider)</li>
      <li><strong>Constraints:</strong> 9 IK solvers (feet, knees, stirrups, hands)</li>
      <li><strong>Meshes:</strong> 13 weighted deform meshes with seamless skinning</li>
      <li><strong>Format:</strong> Spine 4.2 JSON standard wire format</li>
    </ul>
  </div>
</div>

<script>
  let activePlayer = null;

  function switchAnim(name) {{
    if (!activePlayer) return;
    try {{
      activePlayer.animationState.setAnimation(0, name, true);
      document.querySelectorAll('.button-bar .btn').forEach(b => b.classList.remove('active'));
      const activeBtn = document.getElementById('btn-' + (name === 'gun-grab' ? 'gun' : name));
      if (activeBtn) activeBtn.classList.add('active');
      document.getElementById('status').textContent = 'Playing: ' + name;
    }} catch (e) {{
      console.error(e);
    }}
  }}

  window.addEventListener('load', function() {{
    new spine.SpinePlayer("player-container", {{
      skeleton: "raptor.json",
      atlas: "raptor.atlas",
      animation: "run",
      backgroundColor: "#161b22",
      showControls: true,
      premultipliedAlpha: true,
      rawDataURIs: {{
        "raptor.json": "data:application/json;base64,{skel_b64}",
        "raptor.atlas": "data:application/octet-stream;base64,{atlas_b64}",
        "raptor.png": "data:image/png;base64,{img_b64}"
      }},
      success: function(player) {{
        activePlayer = player;
        document.getElementById('status').textContent = 'Active: Run (Sprint) | Speed: 1.0x';
        document.getElementById('status').style.color = '#3fb950';
      }},
      error: function(player, reason) {{
        document.getElementById('status').textContent = 'Spine error: ' + reason;
        document.getElementById('status').style.color = '#f85149';
      }}
    }});
  }});
</script>

</body>
</html>
"""

    preview_path = "Raptor/preview.html"
    with open(preview_path, "w", encoding="utf-8") as pf:
        pf.write(html_content)
    print(f"\n[4/4] Saved interactive HTML preview to {preview_path} ({os.path.getsize(preview_path) // 1024} KB)")

    print("\n" + "=" * 60)
    print("SUCCESS: Raptor walk & run animations built successfully!")
    print("=" * 60)

if __name__ == "__main__":
    main()
