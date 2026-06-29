def height(node):
    if node is None:
        return 0
    
    left = height(node.left)
    right = height(node.right)

    return 1 + max(left,right)


def check(node):
    if node is None:
        return {"height": -1 , "isBalanced": True}
    
    left = check(node.left)
    right = check(node.right)

    left_height = left["height"]
    right_height = right["height"]
    
    left_balanced = left["isBalanced"]
    right_balanced = right["isBalanced"]

    height = 1 + max(left_height,right_height)
    isBalanced = left_balanced and right_balanced and abs(left_height - right_height) <= 1

    return {"height":height,"isBalanced":isBalanced}

diameter = 0

def diameter_check(node):
    if node is None:
        return 0
    
    left = diameter_check(node.left)
    right = diameter_check(node.right)

    diameter = max(diameter, left + right + 2)

    return 1 + max(left,right)


def pathsum(node,k):
    if node is None: 
        return False
    
    remaining = k - node.value

    if node.left is None and node.right is None:
        return remaining == 0
    
    return pathsum(node.left,remaining) or pathsum(node.right,remaining)