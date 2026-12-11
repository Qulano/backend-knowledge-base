import time
from collections import deque
import random

# lts = [x for x in range(50000)]
# start = time.perf_counter()
# for element in range(50_000):
#     if element in lts:
#         True
# print(f"Поиск по списку отработал за {(time.perf_counter() - start):.7f}")

s = {x for x in range(50_000)}
st = time.perf_counter()
for element in range(50_000):
    if element in s:
        True
print(f"Поиск по множеству отработал за {(time.perf_counter() - st):.7f}")

lst = [x for x in range(100_000)]
deq = deque(x for x in range(100_000))
start = time.perf_counter()
while lst:
    lst.pop(0)
print(f"Элементы были удалены за {(time.perf_counter() - start):.7f} сек")
start = time.perf_counter()
while deq:
    deq.popleft()
print(f"Элементы были удалены за {(time.perf_counter() - start):.7f} сек")


def two_sum(lst, target):
    seen = {}
    for index, val in enumerate(lst, start=0):
        need = target - val
        if need in seen:
            return f"Индекс первого {seen[need]}, индекс второго {index}"
        seen[val] = index 
    else:
        return "Желаемая пара не нешлась"
print(two_sum([1, 2, 7, 19], 9))
       

ls = [x for x in range(0, 1_000_000, 2)]
def binary_search(lst, target):
    left = 0
    right = len(lst) - 1
    step_count = 0 
    while left <= right:
        step_count += 1
        average = (left + right) // 2
        if lst[average] == target:
            return f"Число под индексом {average}, потратили {step_count} шагов"
        elif target > lst[average]:
            left = average + 1
        else:
            right = average - 1
    return f"Элемент не найден, потратили шагов {step_count}"
print(binary_search(ls, 24))

def is_palindrome(s):
    left = 0
    right = len(s) - 1
    while left < right:
        if not s[left].isalnum():
            left += 1
            continue
        elif not s[right].isalnum():
            right -= 1
            continue
        elif s[left].lower() == s[right].lower():
                left += 1
                right -= 1
        else:
            return False
    return True
print(is_palindrome(",,,"))

def is_valid_brackets(g):
    brs = {
        ")": "(",
        "}": "{",
        "]": "["
    }
    sk = []
    for i in g:
        if i not in brs:
            sk.append(i)
        else:
            if not sk:
                return False
            else:
                if sk.pop() != brs[i]:
                    return False
    return not sk
print(is_valid_brackets("[]]"))

def sum_nested(nested):
    total = 0
    for element in nested:
        if isinstance(element, list):
            total += sum_nested(element)
        else:
            total += element
    return total
print(sum_nested([1, [2, 3], [4, [5, 6]]]))

def bfs(tree, start):
    queue = deque([start])
    result = []
    while queue:
        current = queue.popleft()
        result.append(current)
        queue.extend(tree.get(current, []))
    return result
frends = {
    "Ты": ["Аня", "Боря"],
    "Аня": ["Ваня", "Галя"],
    "Боря": ["Дима"]
}
print(bfs(frends, "Ты"))


# анаграмма
def an(file):
    with open(file, "r", encoding="utf-8") as f:
        result = {}
        for element in f:
            words = element.split()
            for word in words:
                clean_words = word.strip(".!?-,—")
                if not clean_words.isalpha():
                    continue
                key = "".join(sorted(clean_words.lower()))
                if key not in result:
                    result[key] = [clean_words]
                else:
                    result[key].append(clean_words)
        for group in result.values():
            print(group)
# an("test.txt")

# Исходный вид стро из файла
def transform(string):
    if len(string) <= 3:
        return string
    first = string[0]
    last = string[-1]
    heap = list(string[1:-1])
    random.shuffle(heap)
    return first + "".join(heap) + last

def words_heap(read_files):
    with open(read_files, "r", encoding="utf-8") as file:
        current_word = []
        for line in file:
            line_result = []
            for char in line:
                if char.isalpha():
                    current_word.append(char)
                else:
                    if current_word:
                        line_result.append(transform("".join(current_word)))
                        current_word = []
                    line_result.append(char)
            yield "".join(line_result)
        if current_word:
            yield transform("".join(current_word))
file_on_check = words_heap("test.txt")
# for i in file_on_check:
    # print(i, end="")

    

        