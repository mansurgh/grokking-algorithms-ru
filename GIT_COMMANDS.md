# Команды для создания и публикации репозитория на GitHub

## 1. Инициализация Git репозитория (выполнить в папке algorithms_py_ru)

```bash
# Перейти в папку с алгоритмами
cd algorithms_py_ru

# Инициализировать Git репозиторий
git init

# Добавить все файлы
git add .

# Сделать первый коммит
git commit -m "Initial commit: Russian translation of Grokking Algorithms

- Added Python implementations with Russian comments
- Organized by algorithm topics for easy learning
- Included tests for binary search
- Source: https://github.com/egonSchiele/grokking_algorithms"

# Переименовать ветку в main (современный стандарт)
git branch -M main
```

## 2. Создание репозитория на GitHub

1. Зайдите на https://github.com
2. Нажмите "New repository" (зеленая кнопка)
3. Укажите название: например `grokking-algorithms-ru` или `algorithms-russian`
4. Добавьте описание: "Python algorithms from Grokking Algorithms book with Russian comments"
5. Выберите "Public"
6. НЕ создавайте README, .gitignore или LICENSE (у нас уже есть файлы)
7. Нажмите "Create repository"

## 3. Подключение к удаленному репозиторию и загрузка

```bash
# Добавить удаленный репозиторий (замените YOUR_USERNAME и REPO_NAME)
git remote add origin https://github.com/YOUR_USERNAME/REPO_NAME.git

# Загрузить код на GitHub
git push -u origin main
```

## Пример полной последовательности команд:

```bash
cd algorithms_py_ru
git init
git add .
git commit -m "Initial commit: Russian translation of Grokking Algorithms

- Added Python implementations with Russian comments  
- Organized by algorithm topics for easy learning
- Included tests for binary search
- Source: https://github.com/egonSchiele/grokking_algorithms"

git branch -M main
git remote add origin https://github.com/yourusername/grokking-algorithms-ru.git
git push -u origin main
```

## 4. Для последующих изменений:

```bash
# Добавить изменения
git add .

# Создать коммит с описанием изменений
git commit -m "Add new algorithm or fix something"

# Загрузить изменения
git push
```

## 5. Альтернатива - через GitHub CLI (если установлен gh):

```bash
cd algorithms_py_ru
git init
git add .
git commit -m "Initial commit: Russian translation of Grokking Algorithms"

# Создать репозиторий и загрузить одной командой
gh repo create grokking-algorithms-ru --public --push --source=.
```