mashqlar3_2011

# 1 - masala

def reverse_list(lst):
    return lst[::-1]


def swap_ends(lst):
    if len(lst) < 2:
        return lst
    lst[0], lst[-1] = lst[-1], lst[0]
    return lst



def sort_alpha(lst):
    return sorted(lst)



def length_list(lst):
    return len(lst)



words = ['apple', 'banana', 'cherry', 'date']

print("Asl ro‘yxat:", words)
print("Teskari ro‘yxat:", reverse_list(words))
print("Boshi va oxiri almashgan ro‘yxat:", swap_ends(words.copy()))
print("Alifbo tartibidagi ro‘yxat:", sort_alpha(words))
print("Ro‘yxat uzunligi:", length_list(words))

# 2 - masala
def reverse_list(lst):
    return lst[::-1]

def swap_ends(lst):
    if len(lst) < 2:
        return lst
    lst[0], lst[-1] = lst[-1], lst[0]
    return lst


def sort_alpha(lst):
    return sorted(lst)


def length_list(lst):
    return len(lst)


words = ['apple', 'banana', 'cherry', 'date']

print("Asl ro‘yxat:", words)
print("Teskari ro‘yxat:", reverse_list(words))
print("Boshi va oxiri almashgan ro‘yxat:", swap_ends(words.copy()))
print("Alifbo tartibida:", sort_alpha(words))
print("Ro‘yxat uzunligi:", length_list(words))

# 3 - masala

def filter_evens(lst):
    return [x for x in lst if x % 2 == 0]


def sum_evens(lst):
    return sum(x for x in lst if x % 2 == 0)

def sort_evens(lst):
    evens = [x for x in lst if x % 2 == 0]
    return sorted(evens)


def add_even(lst, num):
    if num % 2 == 0:
        lst.append(num)
    return lst

nums = [1, 2, 3, 4, 5, 6, 7, 8]

print("Asl ro‘yxat:", nums)
print("Juft sonlar:", filter_evens(nums))
print("Juft sonlar yig‘indisi:", sum_evens(nums))
print("Juft sonlar tartiblangan:", sort_evens(nums))
print("10 qo‘shilgan ro‘yxat:", add_even(nums.copy(), 10))
