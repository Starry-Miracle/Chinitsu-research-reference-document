## wow this is so slow... but I am to lazy to fix the code :3

f = open("13tiles.txt", "w")
f.write("")
f.close()

tile_count = 13

# 01234567890
# 02000000000 
# 00200000000
# 00020000000
# 00002000000
# 00000200000
# 00000020000
# 00000002000
# 00000000200
# 00000000020

p1 = 2*5**8
p2 = 2*5**7
p3 = 2*5**6
p4 = 2*5**5
p5 = 2*5**4
p6 = 2*5**3
p7 = 2*5**2
p8 = 2*5**1
p9 = 2

p = [p1,p2,p3,p4,p5,p6,p7,p8,p9]
      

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
    f = open("13tiles.txt", "a")
    f.write(str(s)+'\n')
    f.close()

tenpai_value = []
 
with open('14tiles.txt', 'r') as file:
    for line in file:
        tenpai_value.append(int(line))
tenpai_value.sort()

for x in range(1943750+1):          ## 444200000 (base 5) + 1
    if not helper_check_base5(x):
        continue
    for y in range(9):
        test_add_val = y
        target = x + 5 ** test_add_val
        
        if target in tenpai_value:
            helper_write_to_file(x)
            break
 
def clean_file(file_path):
    with open(file_path, 'r') as infile:
        # Read all lines and convert them to a set to remove duplicates
        numbers = set(infile.read().strip().splitlines())

    # Convert the set back to a sorted list of numbers
    sorted_numbers = sorted(map(int, numbers))

    with open(file_path, 'w') as outfile:
        for number in sorted_numbers:
            outfile.write(f"{number}\n")  # Write each number on a new line

clean_file('13tiles.txt') 
  
 
 
 
 
 
 
 
 
 
 
 
 
 
 