def quicksort(array):
  if len(array) < 2:
    # базовый случай: массивы из 0 или 1 элемента уже "отсортированы"
    return array
  else:
    # рекурсивный случай
    pivot = array[0]
    # подмассив всех элементов меньше либо равных опорному
    less = [i for i in array[1:] if i <= pivot]
    # подмассив всех элементов больше опорного
    greater = [i for i in array[1:] if i > pivot]
    return quicksort(less) + [pivot] + quicksort(greater)

if __name__ == "__main__":
  print(quicksort([10, 5, 2, 3]))