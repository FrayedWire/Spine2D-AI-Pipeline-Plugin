import json

with open('Raptor/reference_spine/raptor-pro.json') as f:
    data = json.load(f)

walk = data['animations']['walk']
print('Walk keys:', list(walk.keys()))

print('\nBones animated in walk (with their property timelines):')
for bname, timelines in sorted(walk.get('bones', {}).items()):
    props = list(timelines.keys())
    print(f'  {bname:28s}: {", ".join(props)}')

print('\nIK animated in walk:')
for ik_name, kfs in walk.get('ik', {}).items():
    print(f'  {ik_name:28s}: {len(kfs)} keyframes')

print('\nSlots animated in walk:')
for sname, stimelines in walk.get('slots', {}).items():
    print(f'  {sname:28s}: {list(stimelines.keys())}')

