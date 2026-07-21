# canteen

def checklane(min, items, haspass):
    if haspass == True:
        return "ok"
    elif min < 10 and items <= 3:
        return "ok"
    else:
        return "no"

studs = [
    {"name": "Marco", "min": 8, "items": 2, "haspass": False},
    {"name": "Diane", "min": 15, "items": 1, "haspass": False},
    {"name": "Kyle", "min": 5, "items": 6, "haspass": False},
    {"name": "Ella", "min": 20, "items": 5, "haspass": True},
]

total = 0

for x in studs:
    name = x["name"]
    minutes = x["min"]
    items = x["items"]
    pass_holder = x["haspass"]
    
    result = checklane(minutes, items, pass_holder)
    
    if result == "ok":
        print(name, "Fast lane approved")
        total = total + 1
    else:
        print(name, "Use regular line - you have", minutes, "minutes left")

print("Total students approved for fast lane:", total)