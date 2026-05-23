def sort_time_activity(items: list):
    items.sort(key = lambda t: time_con(t.split(",")[0]))
    return items

def time_con(tm: str):
    h_m = tm.split(":")
    h, m = int(h_m[0]), int(h_m[1].split()[0])
    if "PM" in tm and h != 12:
        return (h+12, m)
    elif "AM" in tm and h == 12:
        return (0, m)
    else:
        return (h, m)

tokens = input().split(', ')
items = [', '.join(tokens[i:i+2]).strip('"') for i in range(0, len(tokens), 2)]

result = sort_time_activity(items)
print("\n".join(result))
