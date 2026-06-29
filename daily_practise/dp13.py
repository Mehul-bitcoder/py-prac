
pattern = "{(})"

def matching_brackets(string:str):
    stack = []
    mathing_pairs = {
        ")": "(",
        "}":"{",
        "]":"["
    }

    for char in string:
        if stack:
            top_element = stack[-1]
            if char in mathing_pairs:
                if top_element == mathing_pairs[char]:
                    stack.pop()
            else:
                stack.append(char)
        else:
            stack.append(char)

    return len(stack) == 0
    

print("result", matching_brackets(pattern))