lines = []
squares = 0

with open("input.txt", "r") as f:
    for line in f:
        lines.append(line.strip())

hashtags = []
for i in range(len(lines)):
    for char in range(len(lines[i])):
        if lines[i][char] == "#":
            hashtags.append((i, char))

for char in range(len(hashtags)):
    for char2 in range(char + 1, len(hashtags)):
        i, c1 = hashtags[char]
        j, c2 = hashtags[char2]
        dr = j - i
        dc = c2 - c1
        for perp_dr, perp_dc in [(-dc, dr), (dc, -dr)]:
            r3 = j + perp_dr
            c3 = c2 + perp_dc
            r4 = i + perp_dr
            c4 = c1 + perp_dc
            if (0 <= r3 < len(lines) and 0 <= c3 < len(lines[r3]) and
                0 <= r4 < len(lines) and 0 <= c4 < len(lines[r4])):
                if lines[r3][c3] == "#" and lines[r4][c4] == "#":
                    squares += 1
print(squares // 4)