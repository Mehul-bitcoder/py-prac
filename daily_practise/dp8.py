def height(node):
    if node is None: 
        return -1
    
    left = height(node.left)
    right = height(node.right)

    return 1 + max(left,right)


def count(node):
    if node is None:
        return 0
    
    left = count(node.left)
    right = count(node.right)

    return 1 + left + right


def check(node):
    if node is None:
        return {"height":-1,"isBalanced":True}

    left = check(node.left)
    right = check(node.right)

    # extract values
    left_height = left["height"]
    left_balanced = left["isBalanced"]

    right_height = right["height"]
    right_balanced = right["isBalanced"]

    # compute height
    height = 1 + max(left_height,right_height)
    # compute balanced
    isBalanced = left_balanced and right_balanced and abs(left_height - right_height) <= 1

    return {"height":height,"isBalanced":isBalanced}


diameter = 0   # global

def diameter_node(node):
    if node is None:
        return -1
    
    left = height(node.left)
    right = height(node.right)

    diameter = max(diameter, left + right + 2)

    return 1 + max(left, right)




def height(node):
    if node is None:
        return 0
    
    left = height(node.left)
    right = height(node.right)

    return 1 + max(left,right)


def countNodes(node):
    if node is None: 
        return 0
    
    left = countNodes(node.left)
    right = countNodes(node.right)

    return 1 + left + right 

def sumNodes(node):
    if node is None: 
        return 0
    
    left = sumNodes(node.left)
    right = sumNodes(node.right)

    return node.value + left + right


def check(node):

    if node is None:
        return 0
    
    left = check(node.left)
    right = check(node.right)

    if left == -1 or right == -1:
        return -1
    

    if (abs(left - right) > 1):
        return -1
    
    return 1 + max(left,right)


def balanced_tree(node):
    val = check(node) 

    if val != -1:
        return True
    
    return False

    

max_diameter = 0




def diameter(node):
    max_diameter = 0

    def dfs(node):
        nonlocal max_diameter
        
        if node is None:
            return 0
        
        left = dfs(node.left)
        right = dfs(node.right)

        max_diameter = max(max_diameter, left + right)

        return 1 + max(left,right)
    
    dfs(node)
    return max_diameter



def lca(root,p,q):
    if root is None:
        return None

    if root == p or root == q:
        return root
    
    left = lca(root.left,p,q)
    right = lca(root.right,p,q)

    if left and right: 
        return root
    
    return left or right


def hasPathSum(node,k):
    if node is None: 
        return False
    
    remaining = k - node.value 

    if node.left is None and node.right is None: 
        return remaining == 0

    return hasPathSum(node.left,remaining) or hasPathSum(node.right,remaining)        
