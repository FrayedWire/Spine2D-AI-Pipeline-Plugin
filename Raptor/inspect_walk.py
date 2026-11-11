import json

with open('Raptor/reference_spine/raptor-pro.json') as f:
    data = json.load(f)

walk = data['animations']['walk']
print('Walk keys:', list(walk.keys()))
print('\nIK timelines in walk:')
for ik_name, kfs in walk.get('ik', {}).items():
    print(f'  IK {ik_name}: {kfs}')

print('\nKey bone timelines in walk:')
bones_to_check = ['front-foot-target', 'back-foot-target', 'hip', 'front-leg-target', 'back-leg-target', 'tail1', 'tail2', 'tail5', 'tail10', 'head', 'jaw', 'spineboy-hip', 'spineboy-torso']
for b in bones_to_check:
    if b in walk.get('bones', {}):
        kinds = list(walk['bones'][b].keys())
        print(f'  Bone {b}: {kinds}')
        for kind, kfs in walk['bones'][b].items():
            first_t = kfs[0].get('time', 0)
            last_t = kfs[-1].get('time', 0)
            print(f'     {kind}: {len(kfs)} frames (t={first_t} .. {last_t})')

