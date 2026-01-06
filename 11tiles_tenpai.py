f = open("11tiles_tenpai.txt", "w")
f.write("")
f.close()

tile_count = 11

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

s1 = 5**8
s2 = 5**7
s3 = 5**6
s4 = 5**5
s5 = 5**4
s6 = 5**3
s7 = 5**2
s8 = 5**1
s9 = 1

s = [s1,s2,s3,s4,s5,s6,s7,s8,s9]
      

# 進位 = wrong (there does not have 5x same tiles)
def helper_check_base5(n):
    #sum = ""
    total = 0
    while n:
        #sum = str(n % 5) + sum
        total += (n % 5)
        n //= 5
    if total == tile_count:
        return True
    else:
        return False
        
def helper_write_to_file(s):
    f = open("11tiles_tenpai.txt", "a")
    f.write(str(s)+'\n')
    f.close()

agari_value = []
 
with open('11tiles.txt', 'r') as file:
    for line in file:
        agari_value.append(int(line))
agari_value.sort()

with open('10tiles.txt', 'r') as file:
    for line in file:
        val = int(line)
        for x in range(9):
            newval = val + s[x]
            if (helper_check_base5(newval)):
                if not newval in agari_value:
                    helper_write_to_file(newval)
 
def clean_file(file_path):
    with open(file_path, 'r') as infile:
        # Read all lines and convert them to a set to remove duplicates
        numbers = set(infile.read().strip().splitlines())

    # Convert the set back to a sorted list of numbers
    sorted_numbers = sorted(map(int, numbers))

    with open(file_path, 'w') as outfile:
        for number in sorted_numbers:
            outfile.write(f"{number}\n")  # Write each number on a new line

clean_file('11tiles_tenpai.txt')  
 
 
 
 
 
 
 
 
 
 
 
 
 
 