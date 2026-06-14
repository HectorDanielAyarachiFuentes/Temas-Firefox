import re
import random

files = ['pajaro-amarillo-v3.svg','pajaro-rojo-v3.svg','pajaro-violeta-v3.svg','pajaro-loco-v3.svg','pajarote.svg']
random.seed(42)

for f in files:
    with open(f, encoding='utf-8') as file:
        content = file.read()
        
    def repl(m):
        anim = m.group(1)
        dur = float(m.group(2))
        new_dur = round(dur * random.uniform(0.7, 1.5), 2)
        delay = round(random.uniform(0.1, 3.0), 2)
        rest = m.group(3)
        return f"animation: {anim} {new_dur}s infinite {rest};\n    animation-delay: -{delay}s"
        
    new_content = re.sub(r'animation:\s+(flap|beakTalk|lookAround|wagTail)\s+([\d\.]+)s\s+infinite\s+([a-zA-Z-]+)', repl, content)
    
    with open(f, 'w', encoding='utf-8') as file:
        file.write(new_content)
