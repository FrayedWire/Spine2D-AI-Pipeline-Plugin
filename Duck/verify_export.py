import json

with open('export/duck.json') as f:
    d = json.load(f)

print('Skeleton:', d['skeleton'])
print('Bones count:', len(d['bones']))
print('Slots count:', len(d['slots']))
print('Skins count:', len(d['skins']))
print('Default skin attachments:', list(d['skins'][0]['attachments'].keys()))
print('Animations:', list(d['animations'].keys()))
for name, a in d['animations'].items():
    print(f"  Animation '{name}': {len(a.get('bones', {}))} animated bones")
    for bname, timelines in a.get('bones', {}).items():
        print(f"    bone {bname:14s}: {list(timelines.keys())}")

