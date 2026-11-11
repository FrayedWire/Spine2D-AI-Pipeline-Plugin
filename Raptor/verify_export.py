import json
import os
import sys

def verify():
    export_dir = "Raptor/export"
    json_path = os.path.join(export_dir, "raptor.json")
    atlas_path = os.path.join(export_dir, "raptor.atlas")
    png_path = os.path.join(export_dir, "raptor.png")

    assert os.path.exists(json_path), f"Missing {json_path}"
    assert os.path.exists(atlas_path), f"Missing {atlas_path}"
    assert os.path.exists(png_path), f"Missing {png_path}"

    with open(json_path, "r") as f:
        data = json.load(f)

    # 1. Bones
    bones = data.get("bones", [])
    bone_names = set(b["name"] for b in bones)
    assert len(bone_names) == len(bones), "Duplicate bone names!"
    for b in bones:
        p = b.get("parent")
        if p:
            assert p in bone_names, f"Unknown parent '{p}' on bone '{b['name']}'"
    print(f"✓ Bones: {len(bones)} valid bones, hierarchy clean.")

    # 2. IK
    ik_list = data.get("ik", [])
    ik_names = set(ik["name"] for ik in ik_list)
    for ik in ik_list:
        target = ik["target"]
        assert target in bone_names, f"Unknown IK target '{target}' in IK '{ik['name']}'"
        for b in ik["bones"]:
            assert b in bone_names, f"Unknown IK bone '{b}' in IK '{ik['name']}'"
    print(f"✓ IK: {len(ik_list)} valid IK constraints.")

    # 3. Slots
    slots = data.get("slots", [])
    slot_names = set(s["name"] for s in slots)
    for s in slots:
        assert s["bone"] in bone_names, f"Unknown bone '{s['bone']}' in slot '{s['name']}'"
    print(f"✓ Slots: {len(slots)} valid slots.")

    # 4. Animations
    animations = data.get("animations", {})
    assert "walk" in animations, "Missing 'walk' animation!"
    assert "run" in animations, "Missing 'run' animation!"

    for anim_name in ["walk", "run"]:
        anim = animations[anim_name]
        print(f"\nVerifying animation '{anim_name}':")
        # Check bones
        for bname, timelines in anim.get("bones", {}).items():
            assert bname in bone_names, f"Unknown bone '{bname}' in anim '{anim_name}'"
            for kind, frames in timelines.items():
                prev_t = -1.0
                for i, kf in enumerate(frames):
                    t = kf.get("time", 0.0)
                    assert t >= prev_t, f"Non-monotonic time on {bname}.{kind} at frame {i}"
                    prev_t = t
                    if "curve" in kf and isinstance(kf["curve"], list):
                        c = kf["curve"]
                        expected_len = 4 if kind == "rotate" else 8
                        assert len(c) == expected_len, f"Wrong curve len {len(c)} (expected {expected_len}) on {bname}.{kind} frame {i}"

        # Check loop continuity (start vs end)
        for bname, timelines in anim.get("bones", {}).items():
            for kind, frames in timelines.items():
                if len(frames) >= 2:
                    f0 = frames[0]
                    fN = frames[-1]
                    if kind == "rotate":
                        v0 = f0.get("value", 0.0)
                        vN = fN.get("value", 0.0)
                        diff = abs(v0 - vN)
                        assert diff < 0.05, f"Loop mismatch on {bname}.rotate: start={v0}, end={vN}"
                    elif kind == "translate":
                        x0, y0 = f0.get("x", 0.0), f0.get("y", 0.0)
                        xN, yN = fN.get("x", 0.0), fN.get("y", 0.0)
                        assert abs(x0 - xN) < 0.1 and abs(y0 - yN) < 0.1, f"Loop mismatch on {bname}.translate: ({x0},{y0}) vs ({xN},{yN})"

        print(f"  ✓ {anim_name} animation fully verified: monotonic time, wire-format bezier curves, seamless loop!")

    print("\n" + "=" * 50)
    print("ALL VERIFICATIONS PASSED SUCCESSFULLY!")
    print("=" * 50)

if __name__ == "__main__":
    verify()

