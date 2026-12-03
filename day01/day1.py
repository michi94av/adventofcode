#I'm trying my best here
#relearning all the python syntax
#internally crying

'''
open/read file
ingest numbers as list
sort through list 
find most common variable followed by second most common and third (Loop? Iterator?)
put in new list 
multply list
'''


def get_int(filename):
    with open(filename, 'r') as in_file:
        return [int(line) for line in in_file if line.strip()]

def count_high(currentlist):
    higher_count = 0
    num = 0
    for x in currentlist:
        counter = currentlist.count(x)
        if counter > higher_count:
            higher_count = counter
            num = x

    return(num)

def remove_var(num, currentlist):
    while num in currentlist:
        currentlist.remove(num)

    return(currentlist)

def low_count(currentlist):
    lower_count = len(currentlist)
    num = 0
    for x in currentlist:
        counter = currentlist.count(x)
        if counter < lower_count:
            lower_count = counter
            num = x

    return(num)    

alist = get_int("/home/aguilavf/workplace/adventCodeFun/numbers.txt")
#print(alist)
first_num = count_high(alist)
print(first_num)
secondlist = (remove_var(first_num, alist))
second_num = count_high(secondlist)
print(second_num)
lastlist = (remove_var(second_num, secondlist))
third_num = count_high(lastlist)
print(third_num)
answer = first_num * second_num * third_num
print(answer)
first_low = low_count(lastlist)
print(first_low)
lowlist = (remove_var(first_low, lastlist))
second_low = low_count(lowlist)
print(second_low)
lowerlist = (remove_var(second_low, lowlist))
third_low = low_count(lowerlist)
print(third_low)
parttwo = first_low * second_low * third_low
print(parttwo)