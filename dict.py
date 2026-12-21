std={"name":"dinu","age":19,"jobsearch":"ai_engineer"}
print(std["name"])
print(sorted(std))
print(min(std))
print(max(std))
print(len(std))
print("age"in std)
del std["age"]
print(max(std.values()))
std["name"]="bhanu"
print(std)
