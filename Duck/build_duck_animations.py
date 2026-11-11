import json
import math
from setup_rig import bones_def, slots_def, attachments_def

EASE = [0.25, 0, 0.75, 1]
EASE_IN = [0.42, 0, 1, 1]
EASE_OUT = [0, 0, 0.58, 1]
EASE_BOUNCE = [0.34, 1.56, 0.64, 1]
EASE_FAST = [0.4, 0, 0.2, 1]

def kf(t, angle=None, x=None, y=None, curve=EASE):
    item = {"time": round(t, 4)}
    if angle is not None:
        item["angle"] = round(angle, 2)
    if x is not None:
        item["x"] = round(x, 2)
    if y is not None:
        item["y"] = round(y, 2)
    if curve is not None:
        item["curve"] = curve
    return item

# ─────────────────────────────────────────────────────────────────────────────
# 1. RUN FOR LIFE (Frantic, terrified cartoon panic run! D = 0.4s)
# ─────────────────────────────────────────────────────────────────────────────
def gen_run_for_life():
    D = 0.4
    Q1 = 0.1
    Q2 = 0.2
    Q3 = 0.3
    
    bones = {}
    
    bones["hip"] = {
        "translate": [
            kf(0.00, x=0, y=0, curve=None),
            kf(Q1,   x=4, y=16, curve=EASE_OUT),
            kf(Q2,   x=0, y=-4, curve=EASE_IN),
            kf(Q3,   x=4, y=16, curve=EASE_OUT),
            kf(D,    x=0, y=0,  curve=EASE_IN),
        ],
        "rotate": [
            kf(0.00, angle=16, curve=None),
            kf(Q1,   angle=12, curve=EASE),
            kf(Q2,   angle=18, curve=EASE),
            kf(Q3,   angle=12, curve=EASE),
            kf(D,    angle=16, curve=EASE),
        ]
    }
    
    bones["torso"] = {
        "rotate": [
            kf(0.00, angle=10, curve=None),
            kf(Q1,   angle=16, curve=EASE_FAST),
            kf(Q2,   angle=8,  curve=EASE_FAST),
            kf(Q3,   angle=16, curve=EASE_FAST),
            kf(D,    angle=10, curve=EASE_FAST),
        ],
        "translate": [
            kf(0.00, x=0, y=0, curve=None),
            kf(Q1,   x=3, y=1, curve=EASE),
            kf(Q2,   x=-1, y=0, curve=EASE),
            kf(Q3,   x=3, y=1, curve=EASE),
            kf(D,    x=0, y=0, curve=EASE),
        ]
    }
    
    bones["head"] = {
        "rotate": [
            kf(0.00, angle=-4, curve=None),
            kf(Q1,   angle=-10, curve=EASE_FAST),
            kf(Q2,   angle=2,   curve=EASE_FAST),
            kf(Q3,   angle=-10, curve=EASE_FAST),
            kf(D,    angle=-4,  curve=EASE_FAST),
        ],
        "translate": [
            kf(0.00, x=0, y=0, curve=None),
            kf(Q1,   x=4, y=-2, curve=EASE),
            kf(Q2,   x=-2, y=1, curve=EASE),
            kf(Q3,   x=4, y=-2, curve=EASE),
            kf(D,    x=0, y=0,  curve=EASE),
        ]
    }
    
    bones["beak"] = {
        "rotate": [
            kf(0.00, angle=-5,  curve=None),
            kf(0.05, angle=-16, curve=EASE_FAST),
            kf(0.10, angle=-7,  curve=EASE_FAST),
            kf(0.15, angle=-15, curve=EASE_FAST),
            kf(0.20, angle=-6,  curve=EASE_FAST),
            kf(0.25, angle=-17, curve=EASE_FAST),
            kf(0.30, angle=-8,  curve=EASE_FAST),
            kf(0.35, angle=-15, curve=EASE_FAST),
            kf(D,    angle=-5,  curve=EASE_FAST),
        ],
        "scale": [
            kf(0.00, x=1.0,  y=1.0,  curve=None),
            kf(0.10, x=0.95, y=1.18, curve=EASE_FAST),
            kf(0.20, x=1.05, y=0.98, curve=EASE_FAST),
            kf(0.30, x=0.95, y=1.18, curve=EASE_FAST),
            kf(D,    x=1.0,  y=1.0,  curve=EASE_FAST),
        ]
    }
    
    bones["eye_left"] = {
        "rotate": [
            kf(0.00, angle=10,  curve=None),
            kf(0.08, angle=-8,  curve=EASE_FAST),
            kf(0.18, angle=22,  curve=EASE_BOUNCE),
            kf(0.28, angle=-6,  curve=EASE_FAST),
            kf(0.35, angle=18,  curve=EASE_FAST),
            kf(D,    angle=10,  curve=EASE_FAST),
        ],
        "translate": [
            kf(0.00, x=0, y=0,  curve=None),
            kf(0.10, x=5, y=7,  curve=EASE_OUT),
            kf(0.20, x=-3, y=-2, curve=EASE_IN),
            kf(0.30, x=6, y=8,  curve=EASE_OUT),
            kf(D,    x=0, y=0,  curve=EASE_IN),
        ],
        "scale": [
            kf(0.00, x=1.0,  y=1.0,  curve=None),
            kf(0.10, x=0.92, y=1.20, curve=EASE_BOUNCE),
            kf(0.20, x=1.08, y=0.95, curve=EASE),
            kf(0.30, x=0.90, y=1.22, curve=EASE_BOUNCE),
            kf(D,    x=1.0,  y=1.0,  curve=EASE),
        ]
    }
    
    bones["eye_right"] = {
        "rotate": [
            kf(0.00, angle=12,  curve=None),
            kf(0.10, angle=26,  curve=EASE_BOUNCE),
            kf(0.20, angle=-5,  curve=EASE_FAST),
            kf(0.30, angle=24,  curve=EASE_BOUNCE),
            kf(D,    angle=12,  curve=EASE_FAST),
        ],
        "translate": [
            kf(0.00, x=0, y=0,  curve=None),
            kf(0.12, x=7, y=6,  curve=EASE_OUT),
            kf(0.22, x=-2, y=-3, curve=EASE_IN),
            kf(0.32, x=6, y=7,  curve=EASE_OUT),
            kf(D,    x=0, y=0,  curve=EASE_IN),
        ],
        "scale": [
            kf(0.00, x=1.0,  y=1.0,  curve=None),
            kf(0.12, x=0.90, y=1.22, curve=EASE_BOUNCE),
            kf(0.22, x=1.08, y=0.94, curve=EASE),
            kf(0.32, x=0.92, y=1.20, curve=EASE_BOUNCE),
            kf(D,    x=1.0,  y=1.0,  curve=EASE),
        ]
    }
    
    bones["bowtie"] = {
        "rotate": [
            kf(0.00, angle=-12, curve=None),
            kf(0.07, angle=18,  curve=EASE_FAST),
            kf(0.14, angle=-15, curve=EASE_FAST),
            kf(0.21, angle=16,  curve=EASE_FAST),
            kf(0.28, angle=-14, curve=EASE_FAST),
            kf(0.35, angle=15,  curve=EASE_FAST),
            kf(D,    angle=-12, curve=EASE_FAST),
        ],
        "translate": [
            kf(0.00, x=0, y=0,  curve=None),
            kf(0.10, x=-2, y=3, curve=EASE),
            kf(0.20, x=1, y=-2, curve=EASE),
            kf(0.30, x=-2, y=3, curve=EASE),
            kf(D,    x=0, y=0,  curve=EASE),
        ]
    }
    
    bones["wing_front"] = {
        "rotate": [
            kf(0.00, angle=-45, curve=None),
            kf(0.08, angle=-10, curve=EASE_FAST),
            kf(0.18, angle=65,  curve=EASE_OUT),
            kf(0.28, angle=15,  curve=EASE_FAST),
            kf(D,    angle=-45, curve=EASE_IN),
        ],
        "scale": [
            kf(0.00, x=1.1, y=0.92, curve=None),
            kf(0.18, x=0.9, y=1.15, curve=EASE),
            kf(D,    x=1.1, y=0.92, curve=EASE),
        ]
    }
    
    bones["wing_back"] = {
        "rotate": [
            kf(0.00, angle=45,  curve=None),
            kf(0.10, angle=-40, curve=EASE_IN),
            kf(0.22, angle=-10, curve=EASE_FAST),
            kf(0.32, angle=55,  curve=EASE_OUT),
            kf(D,    angle=45,  curve=EASE_FAST),
        ]
    }
    
    bones["leg_left"] = {
        "rotate": [
            kf(0.00, angle=45,  curve=None),
            kf(Q1,   angle=-15, curve=EASE_FAST),
            kf(Q2,   angle=-60, curve=EASE_IN),
            kf(Q3,   angle=15,  curve=EASE_FAST),
            kf(D,    angle=45,  curve=EASE_OUT),
        ]
    }
    bones["foot_left"] = {
        "rotate": [
            kf(0.00, angle=10,  curve=None),
            kf(Q1,   angle=-35, curve=EASE_FAST),
            kf(Q2,   angle=30,  curve=EASE_FAST),
            kf(Q3,   angle=5,   curve=EASE),
            kf(D,    angle=10,  curve=EASE),
        ]
    }
    
    bones["leg_right"] = {
        "rotate": [
            kf(0.00, angle=-60, curve=None),
            kf(Q1,   angle=15,  curve=EASE_FAST),
            kf(Q2,   angle=45,  curve=EASE_OUT),
            kf(Q3,   angle=-15, curve=EASE_FAST),
            kf(D,    angle=-60, curve=EASE_IN),
        ]
    }
    bones["foot_right"] = {
        "rotate": [
            kf(0.00, angle=30,  curve=None),
            kf(Q1,   angle=5,   curve=EASE),
            kf(Q2,   angle=10,  curve=EASE),
            kf(Q3,   angle=-35, curve=EASE_FAST),
            kf(D,    angle=30,  curve=EASE_FAST),
        ]
    }
    
    bones["feather_1"] = {
        "rotate": [
            kf(0.00, angle=15,  curve=None),
            kf(0.10, angle=-5,  curve=EASE),
            kf(0.20, angle=25,  curve=EASE),
            kf(0.30, angle=-2,  curve=EASE),
            kf(D,    angle=15,  curve=EASE),
        ],
        "translate": [
            kf(0.00, x=0, y=0,   curve=None),
            kf(Q1,   x=-8, y=6,  curve=EASE),
            kf(Q2,   x=-2, y=-4, curve=EASE),
            kf(Q3,   x=-10, y=7, curve=EASE),
            kf(D,    x=0, y=0,   curve=EASE),
        ]
    }
    bones["feather_2"] = {
        "rotate": [
            kf(0.00, angle=-10, curve=None),
            kf(Q1,   angle=18,  curve=EASE),
            kf(Q2,   angle=-18, curve=EASE),
            kf(Q3,   angle=12,  curve=EASE),
            kf(D,    angle=-10, curve=EASE),
        ],
        "translate": [
            kf(0.00, x=0, y=0,   curve=None),
            kf(Q1,   x=-5, y=-5, curve=EASE),
            kf(Q2,   x=-12, y=5, curve=EASE),
            kf(Q3,   x=-4, y=-6, curve=EASE),
            kf(D,    x=0, y=0,   curve=EASE),
        ]
    }
    
    bones["shadow"] = {
        "scale": [
            kf(0.00, x=1.05, y=1.05, curve=None),
            kf(Q1,   x=0.82, y=0.82, curve=EASE_OUT),
            kf(Q2,   x=1.12, y=1.12, curve=EASE_IN),
            kf(Q3,   x=0.80, y=0.80, curve=EASE_OUT),
            kf(D,    x=1.05, y=1.05, curve=EASE_IN),
        ]
    }
    
    return {"bones": bones}

# ─────────────────────────────────────────────────────────────────────────────
# 2. SCREAM PANIC (In Place)
# ─────────────────────────────────────────────────────────────────────────────
def gen_scream_panic():
    D = 0.6
    bones = {}
    
    bones["hip"] = {
        "translate": [
            kf(0.0, x=0, y=0, curve=None),
            kf(0.15, x=0, y=10, curve=EASE_OUT),
            kf(0.30, x=0, y=-2, curve=EASE_IN),
            kf(0.45, x=0, y=8, curve=EASE_OUT),
            kf(D, x=0, y=0, curve=EASE_IN),
        ],
        "rotate": [
            kf(0.0, angle=0, curve=None),
            kf(0.15, angle=-3, curve=EASE),
            kf(0.30, angle=3, curve=EASE),
            kf(0.45, angle=-2, curve=EASE),
            kf(D, angle=0, curve=EASE),
        ]
    }
    
    bones["head"] = {
        "rotate": [
            kf(0.00, angle=0, curve=None),
            kf(0.08, angle=-8, curve=EASE_FAST),
            kf(0.16, angle=8, curve=EASE_FAST),
            kf(0.24, angle=-6, curve=EASE_FAST),
            kf(0.32, angle=7, curve=EASE_FAST),
            kf(0.40, angle=-5, curve=EASE_FAST),
            kf(0.48, angle=6, curve=EASE_FAST),
            kf(D, angle=0, curve=EASE_FAST),
        ]
    }
    
    bones["beak"] = {
        "rotate": [
            kf(0.00, angle=-8, curve=None),
            kf(0.06, angle=-20, curve=EASE_FAST),
            kf(0.12, angle=-5, curve=EASE_FAST),
            kf(0.18, angle=-22, curve=EASE_FAST),
            kf(0.24, angle=-7, curve=EASE_FAST),
            kf(0.30, angle=-20, curve=EASE_FAST),
            kf(0.36, angle=-6, curve=EASE_FAST),
            kf(0.42, angle=-22, curve=EASE_FAST),
            kf(0.48, angle=-7, curve=EASE_FAST),
            kf(D, angle=-8, curve=EASE_FAST),
        ],
        "scale": [
            kf(0.0, x=1.0, y=1.0, curve=None),
            kf(0.15, x=0.9, y=1.25, curve=EASE_BOUNCE),
            kf(0.30, x=1.05, y=0.95, curve=EASE),
            kf(0.45, x=0.92, y=1.22, curve=EASE_BOUNCE),
            kf(D, x=1.0, y=1.0, curve=EASE),
        ]
    }
    
    bones["eye_left"] = {
        "rotate": [
            kf(0.0, angle=0, curve=None),
            kf(0.15, angle=25, curve=EASE_BOUNCE),
            kf(0.30, angle=-10, curve=EASE),
            kf(0.45, angle=20, curve=EASE_BOUNCE),
            kf(D, angle=0, curve=EASE),
        ],
        "scale": [
            kf(0.0, x=1.0, y=1.0, curve=None),
            kf(0.15, x=0.88, y=1.25, curve=EASE_BOUNCE),
            kf(0.30, x=1.05, y=0.95, curve=EASE),
            kf(0.45, x=0.90, y=1.20, curve=EASE_BOUNCE),
            kf(D, x=1.0, y=1.0, curve=EASE),
        ]
    }
    
    bones["eye_right"] = {
        "rotate": [
            kf(0.0, angle=0, curve=None),
            kf(0.15, angle=-15, curve=EASE_BOUNCE),
            kf(0.30, angle=22, curve=EASE),
            kf(0.45, angle=-12, curve=EASE_BOUNCE),
            kf(D, angle=0, curve=EASE),
        ],
        "scale": [
            kf(0.0, x=1.0, y=1.0, curve=None),
            kf(0.15, x=0.90, y=1.22, curve=EASE_BOUNCE),
            kf(0.30, x=1.06, y=0.94, curve=EASE),
            kf(0.45, x=0.92, y=1.20, curve=EASE_BOUNCE),
            kf(D, x=1.0, y=1.0, curve=EASE),
        ]
    }
    
    bones["wing_front"] = {
        "rotate": [
            kf(0.0, angle=-30, curve=None),
            kf(0.12, angle=60, curve=EASE_FAST),
            kf(0.24, angle=-40, curve=EASE_FAST),
            kf(0.36, angle=55, curve=EASE_FAST),
            kf(0.48, angle=-35, curve=EASE_FAST),
            kf(D, angle=-30, curve=EASE_FAST),
        ]
    }
    
    bones["wing_back"] = {
        "rotate": [
            kf(0.0, angle=50, curve=None),
            kf(0.12, angle=-35, curve=EASE_FAST),
            kf(0.24, angle=55, curve=EASE_FAST),
            kf(0.36, angle=-30, curve=EASE_FAST),
            kf(0.48, angle=45, curve=EASE_FAST),
            kf(D, angle=50, curve=EASE_FAST),
        ]
    }
    
    return {"bones": bones}

# ─────────────────────────────────────────────────────────────────────────────
# 3. FAST RUN
# ─────────────────────────────────────────────────────────────────────────────
def gen_fast_run():
    D = 0.5
    Q = D / 4
    bones = {}
    
    bones["hip"] = {
        "translate": [
            kf(0.0, x=0, y=0, curve=None),
            kf(Q, x=2, y=8, curve=EASE_OUT),
            kf(Q*2, x=0, y=-2, curve=EASE_IN),
            kf(Q*3, x=2, y=8, curve=EASE_OUT),
            kf(D, x=0, y=0, curve=EASE_IN),
        ],
        "rotate": [
            kf(0.0, angle=10, curve=None),
            kf(Q, angle=7, curve=EASE),
            kf(Q*2, angle=12, curve=EASE),
            kf(Q*3, angle=7, curve=EASE),
            kf(D, angle=10, curve=EASE),
        ]
    }
    
    bones["torso"] = {
        "rotate": [
            kf(0.0, angle=8, curve=None),
            kf(Q, angle=14, curve=EASE),
            kf(Q*2, angle=8, curve=EASE),
            kf(Q*3, angle=14, curve=EASE),
            kf(D, angle=8, curve=EASE),
        ]
    }
    
    bones["head"] = {
        "rotate": [
            kf(0.0, angle=-4, curve=None),
            kf(Q, angle=-8, curve=EASE),
            kf(Q*2, angle=-2, curve=EASE),
            kf(Q*3, angle=-8, curve=EASE),
            kf(D, angle=-4, curve=EASE),
        ]
    }
    
    bones["leg_left"] = {
        "rotate": [
            kf(0.0, angle=40, curve=None),
            kf(Q, angle=-10, curve=EASE_FAST),
            kf(Q*2, angle=-45, curve=EASE_IN),
            kf(Q*3, angle=10, curve=EASE_FAST),
            kf(D, angle=40, curve=EASE_OUT),
        ]
    }
    bones["foot_left"] = {
        "rotate": [
            kf(0.0, angle=5, curve=None),
            kf(Q, angle=-25, curve=EASE),
            kf(Q*2, angle=20, curve=EASE),
            kf(Q*3, angle=0, curve=EASE),
            kf(D, angle=5, curve=EASE),
        ]
    }
    
    bones["leg_right"] = {
        "rotate": [
            kf(0.0, angle=-45, curve=None),
            kf(Q, angle=10, curve=EASE_FAST),
            kf(Q*2, angle=40, curve=EASE_OUT),
            kf(Q*3, angle=-10, curve=EASE_FAST),
            kf(D, angle=-45, curve=EASE_IN),
        ]
    }
    bones["foot_right"] = {
        "rotate": [
            kf(0.0, angle=20, curve=None),
            kf(Q, angle=0, curve=EASE),
            kf(Q*2, angle=5, curve=EASE),
            kf(Q*3, angle=-25, curve=EASE),
            kf(D, angle=20, curve=EASE),
        ]
    }
    
    bones["wing_front"] = {
        "rotate": [
            kf(0.0, angle=-25, curve=None),
            kf(Q*2, angle=35, curve=EASE),
            kf(D, angle=-25, curve=EASE),
        ]
    }
    bones["wing_back"] = {
        "rotate": [
            kf(0.0, angle=30, curve=None),
            kf(Q*2, angle=-20, curve=EASE),
            kf(D, angle=30, curve=EASE),
        ]
    }
    
    bones["shadow"] = {
        "scale": [
            kf(0.0, x=1.0, y=1.0, curve=None),
            kf(Q, x=0.88, y=0.88, curve=EASE),
            kf(Q*2, x=1.05, y=1.05, curve=EASE),
            kf(Q*3, x=0.88, y=0.88, curve=EASE),
            kf(D, x=1.0, y=1.0, curve=EASE),
        ]
    }
    
    return {"bones": bones}

# ─────────────────────────────────────────────────────────────────────────────
# 4. IDLE PANT
# ─────────────────────────────────────────────────────────────────────────────
def gen_idle_pant():
    D = 1.0
    bones = {}
    
    bones["hip"] = {
        "translate": [
            kf(0.0, x=0, y=0, curve=None),
            kf(0.25, x=0, y=2.5, curve=EASE_OUT),
            kf(0.50, x=0, y=0, curve=EASE_IN),
            kf(0.75, x=0, y=2.5, curve=EASE_OUT),
            kf(D, x=0, y=0, curve=EASE_IN),
        ]
    }
    
    bones["torso"] = {
        "rotate": [
            kf(0.0, angle=2, curve=None),
            kf(0.25, angle=-1, curve=EASE),
            kf(0.50, angle=2, curve=EASE),
            kf(0.75, angle=-1, curve=EASE),
            kf(D, angle=2, curve=EASE),
        ],
        "scale": [
            kf(0.0, x=1.0, y=1.0, curve=None),
            kf(0.25, x=1.04, y=1.02, curve=EASE),
            kf(0.50, x=0.98, y=0.98, curve=EASE),
            kf(0.75, x=1.04, y=1.02, curve=EASE),
            kf(D, x=1.0, y=1.0, curve=EASE),
        ]
    }
    
    bones["head"] = {
        "rotate": [
            kf(0.0, angle=-1, curve=None),
            kf(0.25, angle=3, curve=EASE),
            kf(0.50, angle=-1, curve=EASE),
            kf(0.75, angle=3, curve=EASE),
            kf(D, angle=-1, curve=EASE),
        ]
    }
    
    bones["beak"] = {
        "rotate": [
            kf(0.0, angle=-2, curve=None),
            kf(0.25, angle=-10, curve=EASE),
            kf(0.50, angle=-2, curve=EASE),
            kf(0.75, angle=-10, curve=EASE),
            kf(D, angle=-2, curve=EASE),
        ]
    }
    
    bones["eye_left"] = {
        "translate": [
            kf(0.0, x=0, y=0, curve=None),
            kf(0.5, x=0, y=-2, curve=EASE),
            kf(D, x=0, y=0, curve=EASE),
        ]
    }
    bones["eye_right"] = {
        "translate": [
            kf(0.0, x=0, y=0, curve=None),
            kf(0.5, x=0, y=-2, curve=EASE),
            kf(D, x=0, y=0, curve=EASE),
        ]
    }
    
    return {"bones": bones}

# ─────────────────────────────────────────────────────────────────────────────
# 5. STUMBLE RUN (Duck trips on its webbed feet, almost faceplants, then recovers! D = 0.8s)
# ─────────────────────────────────────────────────────────────────────────────
def gen_stumble_run():
    D = 0.8
    bones = {}
    
    # Hip: drops low, pitches forward heavily, then springs back up
    bones["hip"] = {
        "translate": [
            kf(0.00, x=0,  y=0,   curve=None),
            kf(0.15, x=10, y=-14, curve=EASE_IN),      # stumble drop forward
            kf(0.35, x=18, y=-18, curve=EASE_OUT),     # lowest point near ground
            kf(0.55, x=8,  y=18,  curve=EASE_BOUNCE),  # explosive recovery launch!
            kf(0.70, x=2,  y=5,   curve=EASE),
            kf(D,    x=0,  y=0,   curve=EASE),
        ],
        "rotate": [
            kf(0.00, angle=15, curve=None),
            kf(0.20, angle=42, curve=EASE_IN),      # heavy forward stumble tilt!
            kf(0.35, angle=38, curve=EASE),
            kf(0.55, angle=-8, curve=EASE_BOUNCE),  # backward snap on recovery
            kf(0.70, angle=10, curve=EASE),
            kf(D,    angle=15, curve=EASE),
        ]
    }
    
    # Torso: flattens forward as duck trips
    bones["torso"] = {
        "rotate": [
            kf(0.00, angle=10, curve=None),
            kf(0.20, angle=25, curve=EASE_FAST),
            kf(0.35, angle=20, curve=EASE),
            kf(0.55, angle=-5, curve=EASE_BOUNCE),
            kf(D,    angle=10, curve=EASE),
        ]
    }
    
    # Head: shoots forward, beak nearly scrapes floor
    bones["head"] = {
        "rotate": [
            kf(0.00, angle=-4, curve=None),
            kf(0.25, angle=-20, curve=EASE_FAST),   # head tilted back in alarm
            kf(0.40, angle=-25, curve=EASE),
            kf(0.55, angle=12,  curve=EASE_BOUNCE),
            kf(D,    angle=-4,  curve=EASE),
        ]
    }
    
    # Eyes: stretch to maximum length in horror
    bones["eye_left"] = {
        "translate": [
            kf(0.00, x=0,  y=0,  curve=None),
            kf(0.25, x=12, y=10, curve=EASE_BOUNCE),  # shooting forward
            kf(0.40, x=14, y=8,  curve=EASE),
            kf(0.55, x=-4, y=-4, curve=EASE_IN),
            kf(D,    x=0,  y=0,  curve=EASE),
        ],
        "rotate": [
            kf(0.00, angle=10, curve=None),
            kf(0.25, angle=35, curve=EASE_BOUNCE),
            kf(0.55, angle=-12, curve=EASE),
            kf(D,    angle=10, curve=EASE),
        ],
        "scale": [
            kf(0.00, x=1.0, y=1.0, curve=None),
            kf(0.25, x=0.82, y=1.35, curve=EASE_BOUNCE),
            kf(0.55, x=1.12, y=0.90, curve=EASE),
            kf(D,    x=1.0, y=1.0, curve=EASE),
        ]
    }
    bones["eye_right"] = {
        "translate": [
            kf(0.00, x=0,  y=0,  curve=None),
            kf(0.25, x=10, y=8,  curve=EASE_BOUNCE),
            kf(0.40, x=12, y=6,  curve=EASE),
            kf(0.55, x=-3, y=-3, curve=EASE_IN),
            kf(D,    x=0,  y=0,  curve=EASE),
        ],
        "rotate": [
            kf(0.00, angle=12, curve=None),
            kf(0.25, angle=-25, curve=EASE_BOUNCE),
            kf(0.55, angle=10,  curve=EASE),
            kf(D,    angle=12,  curve=EASE),
        ],
        "scale": [
            kf(0.00, x=1.0, y=1.0, curve=None),
            kf(0.25, x=0.85, y=1.32, curve=EASE_BOUNCE),
            kf(0.55, x=1.10, y=0.92, curve=EASE),
            kf(D,    x=1.0, y=1.0, curve=EASE),
        ]
    }
    
    # Wings: flailing in full circles trying to catch air
    bones["wing_front"] = {
        "rotate": [
            kf(0.00, angle=-45, curve=None),
            kf(0.15, angle=95,  curve=EASE_FAST),
            kf(0.30, angle=-65, curve=EASE_FAST),
            kf(0.45, angle=85,  curve=EASE_FAST),
            kf(0.60, angle=-50, curve=EASE_FAST),
            kf(D,    angle=-45, curve=EASE),
        ]
    }
    bones["wing_back"] = {
        "rotate": [
            kf(0.00, angle=45,  curve=None),
            kf(0.15, angle=-60, curve=EASE_FAST),
            kf(0.30, angle=80,  curve=EASE_FAST),
            kf(0.45, angle=-55, curve=EASE_FAST),
            kf(0.60, angle=60,  curve=EASE_FAST),
            kf(D,    angle=45,  curve=EASE),
        ]
    }
    
    # Legs: tripping tangle and scramble
    bones["leg_left"] = {
        "rotate": [
            kf(0.00, angle=45,  curve=None),
            kf(0.20, angle=-75, curve=EASE_IN),      # foot caught behind
            kf(0.35, angle=-85, curve=EASE),
            kf(0.55, angle=65,  curve=EASE_BOUNCE),  # huge desperate kick forward
            kf(0.70, angle=20,  curve=EASE),
            kf(D,    angle=45,  curve=EASE),
        ]
    }
    bones["leg_right"] = {
        "rotate": [
            kf(0.00, angle=-60, curve=None),
            kf(0.20, angle=60,  curve=EASE_FAST),    # reaching out to brake
            kf(0.35, angle=40,  curve=EASE),
            kf(0.55, angle=-45, curve=EASE_FAST),    # scramble push
            kf(D,    angle=-60, curve=EASE),
        ]
    }
    
    bones["shadow"] = {
        "scale": [
            kf(0.00, x=1.0, y=1.0, curve=None),
            kf(0.35, x=1.35, y=1.25, curve=EASE),   # duck is right against the ground!
            kf(0.55, x=0.70, y=0.70, curve=EASE_BOUNCE), # flying high on recovery!
            kf(D,    x=1.0, y=1.0, curve=EASE),
        ]
    }
    
    return {"bones": bones}

# ─────────────────────────────────────────────────────────────────────────────
# 6. TURBO DASH (Maximum overdrive panic sprint! D = 0.28s)
# ─────────────────────────────────────────────────────────────────────────────
def gen_turbo_dash():
    D = 0.28
    Q1 = D * 0.25
    Q2 = D * 0.50
    Q3 = D * 0.75
    bones = {}
    
    bones["hip"] = {
        "translate": [
            kf(0.00, x=0, y=0, curve=None),
            kf(Q1,   x=3, y=12, curve=EASE_OUT),
            kf(Q2,   x=0, y=-3, curve=EASE_IN),
            kf(Q3,   x=3, y=12, curve=EASE_OUT),
            kf(D,    x=0, y=0,  curve=EASE_IN),
        ],
        "rotate": [
            kf(0.00, angle=24, curve=None),         # extreme horizontal torpedo lean!
            kf(Q1,   angle=20, curve=EASE),
            kf(Q2,   angle=26, curve=EASE),
            kf(Q3,   angle=20, curve=EASE),
            kf(D,    angle=24, curve=EASE),
        ]
    }
    
    bones["torso"] = {
        "rotate": [
            kf(0.00, angle=14, curve=None),
            kf(Q1,   angle=18, curve=EASE_FAST),
            kf(Q2,   angle=12, curve=EASE_FAST),
            kf(Q3,   angle=18, curve=EASE_FAST),
            kf(D,    angle=14, curve=EASE_FAST),
        ]
    }
    
    bones["head"] = {
        "rotate": [
            kf(0.00, angle=-8, curve=None),
            kf(Q1,   angle=-14, curve=EASE_FAST),
            kf(Q2,   angle=-4,  curve=EASE_FAST),
            kf(Q3,   angle=-14, curve=EASE_FAST),
            kf(D,    angle=-8,  curve=EASE_FAST),
        ]
    }
    
    bones["beak"] = {
        "rotate": [
            kf(0.00, angle=-10, curve=None),
            kf(0.04, angle=-22, curve=EASE_FAST),
            kf(0.08, angle=-8,  curve=EASE_FAST),
            kf(0.12, angle=-24, curve=EASE_FAST),
            kf(0.16, angle=-9,  curve=EASE_FAST),
            kf(0.20, angle=-22, curve=EASE_FAST),
            kf(0.24, angle=-8,  curve=EASE_FAST),
            kf(D,    angle=-10, curve=EASE_FAST),
        ]
    }
    
    bones["eye_left"] = {
        "translate": [
            kf(0.00, x=6, y=6, curve=None),
            kf(Q1,   x=10, y=10, curve=EASE_BOUNCE),
            kf(Q2,   x=4,  y=4,  curve=EASE),
            kf(Q3,   x=10, y=10, curve=EASE_BOUNCE),
            kf(D,    x=6,  y=6,  curve=EASE),
        ]
    }
    bones["eye_right"] = {
        "translate": [
            kf(0.00, x=8, y=6, curve=None),
            kf(Q1,   x=12, y=9, curve=EASE_BOUNCE),
            kf(Q2,   x=5,  y=3, curve=EASE),
            kf(Q3,   x=12, y=9, curve=EASE_BOUNCE),
            kf(D,    x=8,  y=6, curve=EASE),
        ]
    }
    
    # Wings: blur buzzing
    bones["wing_front"] = {
        "rotate": [
            kf(0.00, angle=-55, curve=None),
            kf(Q1,   angle=75,  curve=EASE_FAST),
            kf(Q2,   angle=-55, curve=EASE_FAST),
            kf(Q3,   angle=75,  curve=EASE_FAST),
            kf(D,    angle=-55, curve=EASE_FAST),
        ]
    }
    bones["wing_back"] = {
        "rotate": [
            kf(0.00, angle=65,  curve=None),
            kf(Q1,   angle=-50, curve=EASE_FAST),
            kf(Q2,   angle=65,  curve=EASE_FAST),
            kf(Q3,   angle=-50, curve=EASE_FAST),
            kf(D,    angle=65,  curve=EASE_FAST),
        ]
    }
    
    # Legs: high speed windmill
    bones["leg_left"] = {
        "rotate": [
            kf(0.00, angle=55,  curve=None),
            kf(Q1,   angle=-20, curve=EASE_FAST),
            kf(Q2,   angle=-70, curve=EASE_IN),
            kf(Q3,   angle=20,  curve=EASE_FAST),
            kf(D,    angle=55,  curve=EASE_OUT),
        ]
    }
    bones["leg_right"] = {
        "rotate": [
            kf(0.00, angle=-70, curve=None),
            kf(Q1,   angle=20,  curve=EASE_FAST),
            kf(Q2,   angle=55,  curve=EASE_OUT),
            kf(Q3,   angle=-20, curve=EASE_FAST),
            kf(D,    angle=-70, curve=EASE_IN),
        ]
    }
    
    # Feathers: blown straight back in the supersonic slipstream
    bones["feather_1"] = {
        "rotate": [
            kf(0.00, angle=-5, curve=None),
            kf(Q1,   angle=5,  curve=EASE_FAST),
            kf(Q2,   angle=-5, curve=EASE_FAST),
            kf(Q3,   angle=5,  curve=EASE_FAST),
            kf(D,    angle=-5, curve=EASE_FAST),
        ],
        "translate": [
            kf(0.00, x=-18, y=5, curve=None),
            kf(Q2,   x=-25, y=8, curve=EASE),
            kf(D,    x=-18, y=5, curve=EASE),
        ]
    }
    bones["feather_2"] = {
        "rotate": [
            kf(0.00, angle=-15, curve=None),
            kf(Q1,   angle=-8,  curve=EASE_FAST),
            kf(Q2,   angle=-15, curve=EASE_FAST),
            kf(Q3,   angle=-8,  curve=EASE_FAST),
            kf(D,    angle=-15, curve=EASE_FAST),
        ],
        "translate": [
            kf(0.00, x=-22, y=-4, curve=None),
            kf(Q2,   x=-28, y=0,  curve=EASE),
            kf(D,    x=-22, y=-4, curve=EASE),
        ]
    }
    
    bones["shadow"] = {
        "scale": [
            kf(0.00, x=1.0, sy=1.0, curve=None),
            kf(Q1,   x=0.75, y=0.75, curve=EASE),
            kf(Q2,   x=1.10, y=1.10, curve=EASE),
            kf(Q3,   x=0.75, y=0.75, curve=EASE),
            kf(D,    x=1.0, y=1.0, curve=EASE),
        ]
    }
    
    return {"bones": bones}

def main():
    config = {
        "skeleton": {
            "name": "duck_running_for_life",
            "width": 450,
            "height": 400
        },
        "bones": bones_def,
        "slots": slots_def,
        "attachments": attachments_def,
        "animations": {
            "run_for_life": gen_run_for_life(),
            "scream_panic": gen_scream_panic(),
            "stumble_run": gen_stumble_run(),
            "turbo_dash": gen_turbo_dash(),
            "fast_run": gen_fast_run(),
            "idle_pant": gen_idle_pant(),
        }
    }
    
    with open("duck_config.json", "w") as f:
        json.dump(config, f, indent=2)
    print("Saved duck_config.json with 6 animations!")

if __name__ == "__main__":
    main()
