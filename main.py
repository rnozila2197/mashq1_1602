users = {"Tom", "Bob", "Alice", "Tom"}
print(users)

people = ["Mike", "Bill", "Ted"]
users = set(people)
print(users)


users = {"Tom", "Bob", "Alice"}
print(len(users))

users = set()
users.add("Sam")
print(users)

users = {"Tom", "Bob", "Alice"}

user = "Tom"
if user in users:
    users.remove(user)
print(users)


users = {"Tom", "Bob", "Alice"}

users.discard("Tim")
print(users)

users.discard("Tom")
print(users)

users = {"Tom", "Bon", "Alice"}

for user in users:
    print(user)


users = {"Tom", "Bob", "Alice"}
student = users.copy()
print(student)


users = {"Tom", "Bob", "Alice"}
users2 = {"Sam", "Kate", "Bob"}

users3 = users.union(users2)
print(users3)

users = {"Tom", "Bob", "Alice"}
users2 = {"Sam", "Kate", "Bob"}

print(users | users2)

users = {"Tom", "Bob", "Alice"}
users2 = {"Sam", "Kate", "Bob"}

users3 = users.intersection(users2)
print(users3)


users = {"Tom", "Bob", "Alice"}
users2 = {"Sam", "Kate", "Bob"}
users.intersection_update(users2)
print(users)

users = {"Tom", "Bob", "Alice"}
users2 = {"Sam", "Kate", "Bob"}

users3 = users.difference(users2)
print(users3)
print(users - users2)

users = {"Tom", "Bob", "Alice"}
users2 = {"Sam", "Kate", "Bob"}

users3 = users.symmetric_difference(users2)
print(users3)

users4 = users ^ users2
print(users4)

users = {"Tom", "Bob", "Alice"}
users2 = {"Sam", "Kate", "Bob"}

users3 = users.symmetric_difference(users2)
print(users3)

users4 = users ^ users2
print(users4)

users = {"Tom", "Bob", "Alice"}
superusers = {"Sam", "Tom", "Bob", "Alice", "Greg"}

print(users.issubset(superusers))
print(superusers.issubset(users))

users = frozenset({"Tom", "Bob", "Alice"})
