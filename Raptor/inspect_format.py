import json

with open('Raptor/reference_spine/raptor-pro.json') as f:
    data = json.load(f)

walk = data['animations']['walk']
for prop in ['hip', 'front-foot-target', 'back-foot-target', 'tail1']:
    print(f'\nTimeline for {prop}:')
    for kind, frames in walk['bones'][prop].items():
        print(f'  {kind}:')
        for i, kf in enumerate(frames[:3]):
            print(f'    frame {i}: {kf}')

