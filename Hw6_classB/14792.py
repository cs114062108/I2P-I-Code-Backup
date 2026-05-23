def sort_time_activity(items: list):
    items.sort(key = lambda t: time_con(t.split(",")[0]))
    return items

def time_con(tm: str):
    #print(tm[0:2], tm[3:5])
    #h, m = int(tm[0:2]), int(tm[3:5])
    h_m = tm.split(":")
    #print(h_m[0], h_m[1])
    #print(h_m[0], h_m[1].split()[0])
    h, m = int(h_m[0]), int(h_m[1].split()[0])
    #print(f"h = {h}, m = {m}")
    if "PM" in tm and h != 12:
        return (h+12, m)
    elif "AM" in tm and h == 12:
        return (0, m)
    else:
        return (h, m)

tokens = input().split(', ')
items = [', '.join(tokens[i:i+2]).strip('"') for i in range(0, len(tokens), 2)]
#print(items)

result = sort_time_activity(items)
print("\n".join(result))

"""
for task in result:
    tmc = time_con(task.split(",")[0])
    print("%02d:%02d" % (tmc[0], tmc[1]), end="\t")
    print(task)
"""
