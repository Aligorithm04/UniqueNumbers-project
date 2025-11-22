''' task: 1. Unique Numbers Check
Write a Python function that takes a sequence of numbers 
and determines whether all the numbers are different from 
each other.'''



def number_of_numbers():
    while True:
        try:
            main_input = int(("How many numbers would you like to enter?: "))
            if main_input <= 0 and isinstance(main_input, int):
                print("only positive numbers are accepted")   
            else:
                return main_input
            break
        except ValueError:
            print("invalid input, try again")
    
    return main_input



def append_number(value):
    numbers_list = []
    for index in range (value):
        while True:
            try:
                num = int(input(f"please enter the {index + 1} number: "))
                break
            except ValueError:
                print("invalid input, try again")
        numbers_list.append(num)
        return numbers_list



def quick_sort(num_list, low, high):
    if low < high: 
        pivot = low 
        i = low
        j = high 
        while i < j: 
            while num_list[i] <= num_list[pivot] and i < high:
                i+=1 
            while num_list[j] > num_list[pivot]:
                j-=1
            
            if i < j:
                num_list[i], num_list[j] = num_list[j], num_list[i]

        num_list[j], num_list[pivot] = num_list[pivot], num_list[j]

        
        quick_sort(num_list, low, j-1)
        quick_sort(num_list, j+1, high)

        return num_list
    


def check_duplicate(sorted_list):
    for index in range(1, len(sorted_list)):
        if sorted[index] == sorted[index - 1]:
            return True
        return False



def messeges(sorted_list):
    if check_duplicate(sorted_list):
        print("your numbers contain duplicates")
    else:
        print("your numbers does not contain duplicates")



def main():
    n = number_of_numbers
    nums = append_number(n)
    sorted = quick_sort(nums, 0, len(nums) - 1)
    messeges(sorted)



if name == "main":
    main()













    list_delete(l,x)
        if x.prev != nil 
            x.prev.next = x.next
        else l.head = x.next
        if x.next != Nil 
            x.next.prev = x.prev