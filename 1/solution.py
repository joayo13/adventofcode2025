
code = 0
combo_lock = 50


def rotate_left(combo_lock, rotate_amount, code):
    rotated = combo_lock - rotate_amount
    if(rotated == 0):
        code += 1
    while(rotated < 0):
        if(combo_lock == 0 and rotated > -100):
            rotated += 100
        else:
            rotated += 100
            code += 1
        if(rotated == 0):
            code += 1
    combo_lock = rotated
    return code, combo_lock

def rotate_right(combo_lock, rotate_amount, code):
    rotated = combo_lock + rotate_amount
    while(rotated > 99):
        rotated -= 100
        code += 1
    combo_lock = rotated
    return code, combo_lock
    
def main(code, combo_lock):
    with open("1/input.txt") as t:
        for line in t:
            if(line[0] == 'L'):
                code, combo_lock = rotate_left(combo_lock, int(line[1:]), code)
            elif(line[0] == 'R'):
                code, combo_lock = rotate_right(combo_lock, int(line[1:]), code)
        print(code, combo_lock)
main(code, combo_lock)

            



