# 1.5-masala
list1 = [1, 3, 5]
list2 = [2, 4, 6]
list1.extend(list2)
print(list1)
list1.sort()
print(list1)

# 1.6-masala
values = [12, 5, 8, 19, 3, 15]

# Eng katta va eng kichik element
max_val = max(values)
min_val = min(values)
print(max_val)
print(min_val)
print(max_val - min_val)
print(values.index(max_val))
values.remove(min_val)
print(values)

# 1.7-masala
words = ['apple', 'banana', 'cherry', 'date']
rev_words = words[::-1]
rev_words[0], rev_words[-1] = rev_words[-1], rev_words[0]
rev_words.sort()
print(len(rev_words))
print(rev_words)
