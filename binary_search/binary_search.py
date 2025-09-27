class BinarySearch():

  def search_iterative(self, list, item):
    # low и high отслеживают, в какой части списка вы будете выполнять поиск.
    low = 0
    high = len(list) - 1

    # Пока вы не сузили круг до одного элемента...
    while low <= high:
      # ... проверьте средний элемент
      mid = (low + high) // 2
      guess = list[mid]
      # Нашли элемент.
      if guess == item:
        return mid
      # Предположение было слишком большим.
      if guess > item:
        high = mid - 1
      # Предположение было слишком маленьким.
      else:
        low = mid + 1

    # Элемент не существует
    return None

  def search_recursive(self, list, low, high, item):
    # Проверка базового случая
    if high >= low:

        mid = (high + low) // 2
        guess = list[mid]

        # Если элемент находится ровно в середине
        if guess == item:
            return mid

        # Если элемент меньше серединного — он может быть только в левой части
        elif guess > item:
            return self.search_recursive(list, low, mid - 1, item)

        # Иначе элемент может быть только в правой части
        else:
            return self.search_recursive(list, mid + 1, high, item)

    else:
        # Элемента нет в массиве
        return None

if __name__ == "__main__":
  # Нужно создать экземпляр класса, чтобы вызывать его методы
  bs = BinarySearch()
  my_list = [1, 3, 5, 7, 9]

  print(bs.search_iterative(my_list, 3))  # => 1

  # 'None' в Python — это аналог нулевого значения; используем, чтобы обозначить, что элемент не найден.
  print(bs.search_iterative(my_list, -1))  # => None
