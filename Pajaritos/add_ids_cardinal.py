import re

with open('Cute Cardinal Bird Clipart.svg', 'r', encoding='utf-8') as f:
    content = f.read()

counter = [0]
def repl(m):
    counter[0] += 1
    return f'<path id="path_{counter[0]}"'

new_content = re.sub(r'<path\b', repl, content)

with open('pajarote.svg', 'w', encoding='utf-8') as f:
    f.write(new_content)

print(f'Overwrote pajarote.svg with new vector bird and added {counter[0]} IDs.')
