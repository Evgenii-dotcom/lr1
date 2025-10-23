def binary_search(arr, target):
    left, right = 0, len(arr) - 1
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1


input_string = input("Введите элементы списка через пробел: ")
target = int(input("Введите числокоторое хотите найти: "))

my_list_str = input_string.split()

my_list_int = [int(item) for item in my_list_str]

print(f"Элемента {target} найден на позиции {binary_search(my_list_int, target) + 1}")