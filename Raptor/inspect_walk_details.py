import json

with open('Raptor/reference_spine/raptor-pro.json') as f:
    data = json.load(f)

walk = data['animations']['walk']
print(f'Duration: 1.2667s')

targets = ['front-foot-target', 'back-foot-target', 'hip', 'front-leg-target', 'back-leg-target', 'torso1', 'head', 'jaw', 'spineboy-hip', 'tail1', 'tail5', 'tail10']
for t in targets:
    if t in walk.get('bones', {}):
        print(f'\n=== Bone: {t} ===')
        for prop, kfs in walk['bones'][t].items():
            print(f'  {prop}:')
            for kf in kfs:
                time = kf.get('time', 0)
                val_str = ', '.join(f'{k}={v}' for k, v in kf.items() if k not in ('time', 'curve'))
                print(f'    t={time:.4f}s: {val_str}')

