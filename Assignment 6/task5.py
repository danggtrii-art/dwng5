def remove_odds(numbers):
    return [num for num in numbers if num % 2 == 0]
# main program
original_list = [1, 2, 3, 4, 5, 6, 7, 8]
new_list = remove_odds(original_list)
print("Original list:", original_list)
print("Even numbers list:", new_list)