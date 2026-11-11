import json

with open('Raptor/reference_spine/raptor-pro.json') as f:
    data = json.load(f)

bones = data['bones']
ik_list = data.get('ik', [])

print(f'Total bones: {len(bones)}')
print('\nIK constraints:')
for ik in ik_list:
    name = ik.get('name')
    target = ik.get('target')
    b_list = ik.get('bones')
    print(f'  IK {name:25s} -> target: {target:25s} controls bones: {b_list}')

print('\nBone hierarchy sample:')
bone_map = {b['name']: b for b in bones}
children = {}
for b in bones:
    p = b.get('parent')
    children.setdefault(p, []).append(b['name'])

def print_tree(name, depth=0):
    indent = '  ' * depth
    b = bone_map.get(name, {})
    x = b.get('x', 0)
    y = b.get('y', 0)
    rot = b.get('rotation', 0)
    length = b.get('length', 0)
    print(f'{indent}- {name} (pos=({x:.1f},{y:.1f}), rot={rot:.1f}, len={length:.1f})')
    for child in children.get(name, []):
        print_tree(child, depth + 1)

print_tree('root')

