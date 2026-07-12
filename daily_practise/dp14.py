employees = [
    {"id": 1, "name": "Alice", "team": "AI"},
    {"id": 2, "name": "Bob", "team": "Backend"},
    {"id": 3, "name": "Charlie", "team": "AI"},
    {"id": 4, "name": "David", "team": "Platform"},
]

# {
#     "AI": ["Alice", "Charlie"],
#     "Backend": ["Bob"],
#     "Platform": ["David"]
# }

def transform_data(data:list):
    result = {}

    for item in data:
        if item["team"] not in result:
            result[item["team"]] = []
        
        value = result[item["team"]]
        value.append(item["name"])

    return result
        

result = transform_data(employees)
print(("result",result))

documents = [
    {"id": 1, "source": "pdf", "tokens": 320},
    {"id": 2, "source": "web", "tokens": 150},
    {"id": 3, "source": "pdf", "tokens": 280},
    {"id": 4, "source": "web", "tokens": 400},
    {"id": 5, "source": "email", "tokens": 100},
]

def question_two(data):
    result = {}

    for item in data:
        if item["source"] not in result:
            result[item["source"]] = 0

        result[item["source"]] += item["tokens"]

    return result

result = question_two(documents)

print("result",result)