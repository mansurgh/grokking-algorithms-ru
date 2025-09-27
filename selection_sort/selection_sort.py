# Находит наименьшее значение в массиве
def findSmallest(arr):
  # Хранит наименьшее значение
  smallest = arr[0]
  # Хранит индекс наименьшего значения
  smallest_index = 0
  for i in range(1, len(arr)):
    if arr[i] < smallest:
      smallest_index = i
      smallest = arr[i]
  return smallest_index

# Сортировка массива
def selectionSort(arr):
  newArr = []
  for i in range(len(arr)):
      # Находим наименьший элемент в массиве и добавляем его в новый массив
      smallest = findSmallest(arr)
      newArr.append(arr.pop(smallest))
  return newArr

if __name__ == "__main__":
  print(selectionSort([5, 3, 6, 2, 10]))