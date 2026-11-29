# string = ['hello', 'world', 'python']

# print(' '.join(string))
# print(','.join(string))

# print('\n'.join(string))

# print('-'.join(string))
# print(''.join(string))






l = [1,2,2,3]
l2 = [4,5]

l.append(4)
last_item = l.pop()
index = l.index(2)
count = l.count(2)
l.extend(l2)
combined_list = l +l2

l.insert(1,2)
l.remove(2)
l.pop(2)


l = [1, 2, 2, 3]
l2 = [4, 5]

l.append(4)
last_item = l.pop()
index = l.index(2)
count = l.count(2)
l.extend(l2)
combined_list = l + l2

l.insert(1, 2)
l.remove(2)
l.pop(2)

print("l:", l)
print("l2:", l2)
print("last_item:", last_item)
print("index:", index)
print("count:", count)
print("combined_list:", combined_list)




bird_counts = {'kea': 2, 'kaka': 5, 'kea': 3}
bird_count_get = bird_counts.get('kea', 0)
bird_count_keys = bird_counts.keys()
print("bird_counts:", bird_counts)
print("bird_count_get:", bird_count_get)
print("bird_count_keys:", bird_count_keys)