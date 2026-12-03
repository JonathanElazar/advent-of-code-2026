course = "roygbv"

colors = {'r': 0, 'o': 0, 'y': 0, 'g': 0, 'b': 0, 'v': 0}
program = ""

with open ("input.txt") as f:
    old_program = f.read()

for i in range(len(old_program)):
    colors[old_program[i]] += 1

movements = 0

while True:
    if movements >= len(old_program):
        break
    
    if movements == 0:
        char = 'r'
    else:
        char = program[-1]
    
    if char == 'r':
        if colors['r'] > 0:
            program += 'r'
            colors['r'] -= 1
        elif colors['v'] > 0:
            program += 'v'
            colors['v'] -= 1
        elif colors['b'] > 0:
            program += 'b'
            colors['b'] -= 1
        elif colors['g'] > 0:
            program += 'g'
            colors['g'] -= 1
        elif colors['y'] > 0:
            program += 'y'
            colors['y'] -= 1
        elif colors['o'] > 0:
            program += 'o'
            colors['o'] -= 1
    elif char == 'o':
        if colors['o'] > 0:
            program += 'o'
            colors['o'] -= 1
        elif colors['r'] > 0:
            program += 'r'
            colors['r'] -= 1
        elif colors['v'] > 0:
            program += 'v'
            colors['v'] -= 1
        elif colors['b'] > 0:
            program += 'b'
            colors['b'] -= 1
        elif colors['g'] > 0:
            program += 'g'
            colors['g'] -= 1
        elif colors['y'] > 0:
            program += 'y'
            colors['y'] -= 1
    elif char == 'y':
        if colors['y'] > 0:
            program += 'y'
            colors['y'] -= 1
        elif colors['o'] > 0:
            program += 'o'
            colors['o'] -= 1
        elif colors['r'] > 0:
            program += 'r'
            colors['r'] -= 1
        elif colors['v'] > 0:
            program += 'v'
            colors['v'] -= 1
        elif colors['b'] > 0:
            program += 'b'
            colors['b'] -= 1
        elif colors['g'] > 0:
            program += 'g'
            colors['g'] -= 1
    elif char == 'g':
        if colors['g'] > 0:
            program += 'g'
            colors['g'] -= 1
        elif colors['y'] > 0:
            program += 'y'
            colors['y'] -= 1
        elif colors['o'] > 0:
            program += 'o'
            colors['o'] -= 1
        elif colors['r'] > 0:
            program += 'r'
            colors['r'] -= 1
        elif colors['v'] > 0:
            program += 'v'
            colors['v'] -= 1
        elif colors['b'] > 0:
            program += 'b'
            colors['b'] -= 1
    elif char == 'b':
        if colors['b'] > 0:
            program += 'b'
            colors['b'] -= 1
        elif colors['g'] > 0:
            program += 'g'
            colors['g'] -= 1
        elif colors['y'] > 0:
            program += 'y'
            colors['y'] -= 1
        elif colors['o'] > 0:
            program += 'o'
            colors['o'] -= 1
        elif colors['r'] > 0:
            program += 'r'
            colors['r'] -= 1
        elif colors['v'] > 0:
            program += 'v'
            colors['v'] -= 1
    elif char == 'v':
        if colors['v'] > 0:
            program += 'v'
            colors['v'] -= 1
        elif colors['b'] > 0:
            program += 'b'
            colors['b'] -= 1
        elif colors['g'] > 0:
            program += 'g'
            colors['g'] -= 1
        elif colors['y'] > 0:
            program += 'y'
            colors['y'] -= 1
        elif colors['o'] > 0:
            program += 'o'
            colors['o'] -= 1
        elif colors['r'] > 0:
            program += 'r'
            colors['r'] -= 1
    
    movements += 1


step = 0
movements = 1

while True:
    if step >= len(program):
        break

    if program[step] == course[movements % len(course)]:
        step += 1
    
    movements += 1

print(movements - 1)
print(program)