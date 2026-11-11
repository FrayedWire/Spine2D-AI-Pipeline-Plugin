import json
import math
import numpy as np
import cv2
from PIL import Image

# Let's inspect the exact visual alignment of all parts in the setup pose
# and adjust bone positions and attachment offsets until the character looks completely natural!

bones_def = [
    {"name": "root", "x": 0, "y": 0},
    {"name": "shadow", "parent": "root", "x": 0, "y": 0},
    {"name": "hip", "parent": "root", "x": 0, "y": 60, "length": 25, "rotation": 0},
    {"name": "feather_1", "parent": "hip", "x": -60, "y": 25, "rotation": 15},
    {"name": "feather_2", "parent": "hip", "x": -80, "y": -5, "rotation": -10},
    {"name": "leg_right", "parent": "hip", "x": -10, "y": -15, "length": 25, "rotation": -85},
    {"name": "foot_right", "parent": "leg_right", "x": 25, "y": 0, "rotation": 85},
    {"name": "wing_back", "parent": "hip", "x": -25, "y": 20, "length": 30, "rotation": 30},
    {"name": "torso", "parent": "hip", "x": 0, "y": 10, "length": 35, "rotation": 10},
    {"name": "head", "parent": "torso", "x": 25, "y": 30, "length": 30, "rotation": -5},
    {"name": "eye_left", "parent": "head", "x": -10, "y": 22, "rotation": 10},
    {"name": "eye_right", "parent": "head", "x": 15, "y": 22, "rotation": 15},
    {"name": "beak", "parent": "head", "x": 42, "y": 2, "rotation": -10},
    {"name": "bowtie", "parent": "head", "x": 5, "y": -18, "rotation": 0},
    {"name": "wing_front", "parent": "torso", "x": -10, "y": 5, "length": 35, "rotation": -15},
    {"name": "leg_left", "parent": "hip", "x": 12, "y": -15, "length": 25, "rotation": -85},
    {"name": "foot_left", "parent": "leg_left", "x": 25, "y": 0, "rotation": 85},
]

slots_def = [
    {"name": "shadow", "bone": "shadow", "attachment": "shadow"},
    {"name": "feather_2", "bone": "feather_2", "attachment": "feather_2"},
    {"name": "feather_1", "bone": "feather_1", "attachment": "feather_1"},
    {"name": "leg_right", "bone": "leg_right"},
    {"name": "foot_right", "bone": "foot_right", "attachment": "foot_right"},
    {"name": "wing_back", "bone": "wing_back", "attachment": "wing_back"},
    {"name": "torso", "bone": "torso", "attachment": "duck_torso"},
    {"name": "head", "bone": "head", "attachment": "duck_head"},
    {"name": "eye_left", "bone": "eye_left", "attachment": "eye_stalk_left"},
    {"name": "eye_right", "bone": "eye_right", "attachment": "eye_stalk_right"},
    {"name": "beak", "bone": "beak", "attachment": "beak_open"},
    {"name": "bowtie", "bone": "bowtie", "attachment": "bowtie"},
    {"name": "wing_front", "bone": "wing_front", "attachment": "wing_front"},
    {"name": "leg_left", "bone": "leg_left"},
    {"name": "foot_left", "bone": "foot_left", "attachment": "foot_left"},
]

attachments_def = {
    "shadow": {"width": 115, "height": 64, "x": 0, "y": 0},
    "feather_1": {"width": 109, "height": 30, "x": -15, "y": 0},
    "feather_2": {"width": 99, "height": 32, "x": -15, "y": 0},
    "foot_right": {"width": 39, "height": 28, "x": 5, "y": -5},
    "wing_back": {"width": 52, "height": 60, "x": 10, "y": 0},
    "duck_torso": {"width": 133, "height": 80, "x": -5, "y": 10},
    "duck_head": {"width": 125, "height": 68, "x": 12, "y": 12},
    "eye_stalk_left": {"width": 45, "height": 70, "x": 5, "y": 15},
    "eye_stalk_right": {"width": 51, "height": 58, "x": 8, "y": 12},
    "beak_open": {"width": 34, "height": 36, "x": 8, "y": 2},
    "bowtie": {"width": 41, "height": 26, "x": 0, "y": 0},
    "wing_front": {"width": 62, "height": 71, "x": 15, "y": -5},
    "foot_left": {"width": 33, "height": 34, "x": 5, "y": -5},
}

print("Bone count:", len(bones_def))
print("Slot count:", len(slots_def))
print("Attachment count:", len(attachments_def))

