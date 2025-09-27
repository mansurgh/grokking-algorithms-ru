from collections import deque

def person_is_seller(name):
      return name[-1] == 'm'

graph = {}
graph["you"] = ["alice", "bob", "claire"]
graph["bob"] = ["anuj", "peggy"]
graph["alice"] = ["peggy"]
graph["claire"] = ["thom", "jonny"]
graph["anuj"] = []
graph["peggy"] = []
graph["thom"] = []
graph["jonny"] = []

def search(name):
    search_queue = deque()
    search_queue += [name]
    # Так мы отслеживаем, кого уже проверяли раньше.
    searched = set()
    while search_queue:
        person = search_queue.popleft()
        # Проверяем человека только если ещё не проверяли.
        if person in searched:
            continue
        if person_is_seller(person):
            print(person + " — продавец манго!")
            return True
        search_queue += graph[person]
        # Помечаем, что этого человека проверили
        searched.add(person)
    return False

if __name__ == "__main__":
  search("you")