f = open("10tiles_machi.txt", "w")
f.write("")
f.close()

tile_count = 11

tenpai_value = []
 
with open('11tiles.txt', 'r') as file:
    for line in file:
        tenpai_value.append(int(line))
        
tenpai_value.sort()

# 進位 = wrong (there does not have 5x same tiles)
def helper_check_base5(n):
    s = ""
    total = 0
    while n:
        s = str(n % 5) + s
        total += (n % 5)
        n //= 5
    if total == tile_count:
        return True
    else:
        return False
        
def helper_write_to_file(s):
    f = open("10tiles_machi.txt", "a")
    f.write(str(s)+'\n')
    f.close()

with open('10tiles.txt', 'r') as file:
    for line in file:
        value = int(line)
        machi = []
        for x in range(9):
            test_value = value + 5**x
            if not helper_check_base5(test_value):
                continue
            else:
                if test_value in tenpai_value:
                    machi.append(9-x);
        helper_write_to_file(machi)
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 