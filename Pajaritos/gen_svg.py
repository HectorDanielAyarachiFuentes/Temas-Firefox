import random

svg_content = [
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 3000 200" width="100%" height="200" preserveAspectRatio="xMinYMin slice">',
    '  <defs>',
    '    <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="0%">',
    '      <stop offset="0%" stop-color="#EBF2EB" />',
    '      <stop offset="50%" stop-color="#DCEAD8" />',
    '      <stop offset="100%" stop-color="#EBF2EB" />',
    '    </linearGradient>',
    '    <g id="leaf1"><path d="M0,0 C20,20 40,60 20,100 C-10,120 -30,80 -20,40 C-15,20 -10,10 0,0 Z" /></g>',
    '    <g id="leaf2"><path d="M0,0 C15,10 30,40 15,70 C-5,85 -20,55 -15,25 C-10,10 -5,5 0,0 Z" /></g>',
    '    <g id="leaf3"><path d="M0,0 C30,30 60,90 30,150 C-15,180 -45,120 -30,60 C-20,30 -15,15 0,0 Z" /></g>',
    '  </defs>',
    '  <rect width="3000" height="200" fill="url(#bg)" />',
]

colors = ['#8FB98F', '#6B966B', '#7DAE7D', '#5C8A5C', '#9ACD9A', '#A1D6A1', '#85AD85', '#74A674', '#568256']
leaves = ['#leaf1', '#leaf2', '#leaf3']

random.seed(12345)

# Background vines
for x in range(0, 3000, 60):
    if random.random() > 0.4:
        y_end = random.randint(30, 90)
        svg_content.append(f'  <path d="M{x},0 Q{x-10},{y_end//2} {x+5},{y_end}" fill="none" stroke="#75A375" stroke-width="{random.randint(1,2)}" opacity="{random.uniform(0.3, 0.6)}" />')
    
    # Generate leaves
    num_leaves = random.randint(1, 2)
    for _ in range(num_leaves):
        leaf_x = x + random.randint(-30, 30)
        leaf_y = random.randint(-20, 100)
        leaf_type = random.choice(leaves)
        leaf_color = random.choice(colors)
        scale = random.uniform(0.2, 0.5)
        rotate = random.randint(-80, 80)
        opacity = random.uniform(0.4, 0.7)
        
        svg_content.append(f'  <use href="{leaf_type}" fill="{leaf_color}" opacity="{opacity}" transform="translate({leaf_x}, {leaf_y}) scale({scale}) rotate({rotate})" />')

# Foreground big leaves for depth
for x in range(0, 3000, 200):
    if random.random() > 0.5:
        leaf_x = x + random.randint(-40, 40)
        leaf_y = random.randint(-10, 20)
        leaf_type = random.choice(['#leaf2', '#leaf3'])
        leaf_color = random.choice(['#5C8A5C', '#6B966B', '#8FB98F'])
        scale = random.uniform(0.5, 0.8)
        rotate = random.randint(-50, 50)
        svg_content.append(f'  <use href="{leaf_type}" fill="{leaf_color}" opacity="0.9" transform="translate({leaf_x}, {leaf_y}) scale({scale}) rotate({rotate})" />')

svg_content.append('</svg>')

with open('fondo_selva.svg', 'w', encoding='utf-8') as f:
    f.write('\n'.join(svg_content))
