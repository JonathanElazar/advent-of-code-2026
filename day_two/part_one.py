course = "roygbv"

with open ("input.txt") as f:
    program = f.read()

step = 0
movements = 1

while True:
    if step >= len(program):
        break

    if program[step] == course[movements % len(course)]:
        step += 1
    
    movements += 1

print(movements - 1)       