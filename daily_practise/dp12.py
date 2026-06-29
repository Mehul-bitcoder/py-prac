def merge(left,right):
    i = 0
    j = 0
    result = []

    while i < len(left) and j < len(right):
        if(left[i] < right[j]):
            result.append(left[i])
            i+=1
        else: 
            result.append(right[j])
            j+=1

    while i < len(left):
        result.append(left[i])
        i+=1

    while j < len(right):
        result.append(right[j])
        j+=1

    return result



def merge_sort(arr):

    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2

    left = arr[:mid]
    right = arr[mid:]

    left_sorted = merge_sort(left)
    right_sorted = merge_sort(right)

    return merge(left_sorted,right_sorted)


print("merge sort",merge_sort([5,2,3,1]))

def invert_tree(node):
    if node is None:
        return None

    left_inverted = invert_tree(node.left)
    right_inverted = invert_tree(node.right)

    node.left = right_inverted
    node.right = left_inverted

    return node

def is_identical_tree(p,q):

    if p is None and q is None:
        return True
    
    if p is None or q is None:
        return False
    
    if p.value != q.value:
        return False
    
    return is_identical_tree(p.left,q.left) and is_identical_tree(p.right,q.right)

    
