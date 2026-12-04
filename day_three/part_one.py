lines = []
squares = 0

with open("input.txt", "r") as f:
    for line in f:
        lines.append(line.strip())


hashtags = []
for i in range(len(lines)):
    hashtags = []
    for char in range(len(lines[i])):

        if lines[i][char] == "#":
            hashtags.append(char)
    
    for char in range(len(hashtags)):
        for char2 in range(char + 1, len(hashtags)):
            c1 = hashtags[char]
            c2 = hashtags[char2]
            
            width = c2 - c1
            j = i + width 
            

            if j < len(lines):
                if lines[j][c1] == "#" and lines[j][c2] == "#":
                    squares += 1
                    


print(squares)