

ids_count = dict()
with open("input.txt", "r", encoding="utf-8") as file:
    for line in file:
        if line.strip() not in ids_count:
            ids_count[str(line.strip())] = 1
        else:
            ids_count[str(line.strip())] += 1

print(ids_count)
top_3_keys = sorted(ids_count, key=ids_count.get, reverse=False)[:3]

fin_prod = 1
for k in top_3_keys:
    fin_prod *= int(k)
print(top_3_keys)
print(fin_prod)