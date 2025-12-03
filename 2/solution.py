input = "82853534-82916516,2551046-2603239,805115-902166,3643-7668,4444323719-4444553231,704059-804093,32055-104187,7767164-7799624,25-61,636-1297,419403897-419438690,66-143,152-241,965984-1044801,1-19,376884-573880,9440956-9477161,607805-671086,255-572,3526071225-3526194326,39361322-39455443,63281363-63350881,187662-239652,240754-342269,9371-26138,1720-2729,922545-957329,3477773-3688087,104549-119841"
input_list = input.split(',')
result_list = []
def main():
    for item in input_list:
        a_string, b_string = item.split('-')
        a_int = int(a_string)
        b_int = int(b_string)
        split_additive = 0
        if len(a_string) == len(b_string) and len(a_string) % 2 != 0:
            continue
        while a_int <= b_int:
            if len(a_string) % 2 != 0:
                new_a_string = "1"
                print(a_string, b_string)
                for x in range(0, len(a_string)):
                    new_a_string += "0"
                a_string = new_a_string
                print(a_string + "in loop")
                a_int = int(a_string)
            first_half = int(a_string[:len(a_string)//2]) + split_additive
            first_half_doubled = int(str(str(first_half) + str(first_half)))
            if first_half_doubled < a_int:
                split_additive += 1
                continue
            if first_half_doubled > b_int:
                split_additive = 0
            else:
                result_list.append(first_half_doubled)
            split_additive += 1
            a_int = first_half_doubled
main()
print(sum(result_list))

    