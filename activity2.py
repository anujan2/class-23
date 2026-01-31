a = {"blue", "yellow", "red"}
t = {"white", "green", "red", "pink"}

print(a.intersection(t))      # common colors
print(a.union(t))             # all colors without repetition
print(a.difference(t))
print(t.difference(a))
print(a.symmetric_difference(t))
