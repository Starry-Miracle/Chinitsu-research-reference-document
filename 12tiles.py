f = open("12tiles.txt", "w")
f.write("")
f.close()


tile_count = 12

# 01234567890
# 03000000000 
# 00300000000
# 00030000000
# 00003000000
# 00000300000
# 00000030000
# 00000003000
# 00000000300
# 00000000030

k1 = 3*5**8
k2 = 3*5**7
k3 = 3*5**6
k4 = 3*5**5
k5 = 3*5**4
k6 = 3*5**3
k7 = 3*5**2
k8 = 3*5**1
k9 = 3

k = [k1,k2,k3,k4,k5,k6,k7,k8,k9]

# 01234567890
# 01110000000
# 00111000000
# 00011100000
# 00001110000
# 00000111000
# 00000011100
# 00000001110

s1 = 5**8 + 5**7 + 5**6
s2 = 5**7 + 5**6 + 5**5
s3 = 5**6 + 5**5 + 5**4
s4 = 5**5 + 5**4 + 5**3
s5 = 5**4 + 5**3 + 5**2
s6 = 5**3 + 5**2 + 5**1
s7 = 5**2 + 5**1 + 5**0

s = [s1,s2,s3,s4,s5,s6,s7]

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
    f = open("12tiles.txt", "a")
    f.write(str(s)+'\n')
    f.close()


#(4x刻子 / 3x刻子+1x順子/2x刻子+2x順子/1x刻子+3x順子/4x順子)

#a>b>c>d
for a in range(9):
    for b in range(9):
        if a<=b:
            continue
        for c in range(9):
            if b<=c:
                continue
            for d in range(9):
                if c<=d:
                    continue
                #if (a == b) or (a == c) or (a == d) or (b == c) or (b == d) or (c == d) :
                #    continue
                val = k[a] + k[b] + k[c] + k[d]
                if (helper_check_base5(val)):
                    helper_write_to_file(val)

#checked count = 126

#3x刻子+1x順子
for a in range(9):
    for b in range(9):
        if a<=b:
            continue
        for c in range(9):
            if b<=c:
                continue
            for d in range(7):
                val = k[a] + k[b] + k[c] + s[d]
                if (helper_check_base5(val)):
                    helper_write_to_file(val)

#2x刻子+2x順子

for a in range(9):
    for b in range(9):
        if a<=b:
            continue
        for c in range(7):
            for d in range(7):
                val = k[a] + k[b] + s[c] + s[d]
                if (helper_check_base5(val)):
                    helper_write_to_file(val)
  

#1x刻子+3x順子
for a in range(9):
    for b in range(7):
        for c in range(7):
            for d in range(7):
                val = k[a] + s[b] + s[c] + s[d]
                if (helper_check_base5(val)):
                    helper_write_to_file(val)
 

#4x順子  
for a in range(7):
    for b in range(7):
        for c in range(7):
            for d in range(7):
                val = s[a] + s[b] + s[c] + s[d]
                if (helper_check_base5(val)):
                    helper_write_to_file(val) 
 
def clean_file(file_path):
    with open(file_path, 'r') as infile:
        # Read all lines and convert them to a set to remove duplicates
        numbers = set(infile.read().strip().splitlines())

    # Convert the set back to a sorted list of numbers
    sorted_numbers = sorted(map(int, numbers))

    with open(file_path, 'w') as outfile:
        for number in sorted_numbers:
            outfile.write(f"{number}\n")  # Write each number on a new line

clean_file('12tiles.txt') 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 