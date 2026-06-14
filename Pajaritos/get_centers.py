import re
import sys

def get_center(path_id):
    content = open('pajarote.svg', encoding='utf-8').read()
    m = re.search(f'id="{path_id}"[^>]*d="([^"]+)"', content)
    if not m: return None
    d = m.group(1)
    numbers = [float(x) for x in re.findall(r'-?\d+\.?\d*', d)]
    if not numbers: return None
    xs = numbers[0::2]
    ys = numbers[1::2]
    return (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2

print("19:", get_center("path_19"))
print("20:", get_center("path_20"))
print("21:", get_center("path_21"))
print("23:", get_center("path_23"))
