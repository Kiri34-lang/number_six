def find_min_max(arr):
    if not arr:
        return None, None
    return min(arr), max(arr)

def filter_even_numbers(arr):
    return [num for num in arr if num % 2 == 0]

def count_above_average(arr):
    if not arr:
        return 0
    avg = sum(arr) / len(arr)
    return sum(1 for num in arr if num > avg)

def reverse_array(arr):
    return arr[::-1]

if __name__ == "__main__":
    data = [14, 7, 22, 3, 19, 8, 31, 10]
    print("Массив:", data)
    print("Минимум и максимум:", find_min_max(data))
    print("Чётные числа:", filter_even_numbers(data))
    print("Больше среднего:", count_above_average(data))
    print("Обратный порядок:", reverse_array(data))