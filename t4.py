def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr


input_string = input("Введите элементы списка через пробел: ")

my_list_str = input_string.split()

my_list_int = [int(item) for item in my_list_str]

print(f"Отсортированный список: {bubble_sort(my_list_int)}")