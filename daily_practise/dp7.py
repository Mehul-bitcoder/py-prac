# Recursion practice

def print_1_n(n):

    if n == 1: 
        print(n)
        return 

    print_1_n(n-1)
    print(n)

# print_1_n(5)

def print_n_1(n):
    if n == 0:
        return 
    print(n)
    print_n_1(n-1)

# print_n_1(6)


def sum_n(n):
    if n == 0:
        return 0

    return n + sum_n(n-1)

print("sum of n",sum_n(5))


def reverse_arr(arr):
    
    def solve(left, right):
        if left >= right:
            return
        
        arr[left], arr[right] = arr[right], arr[left]
        solve(left + 1, right - 1)
    
    solve(0, len(arr) - 1)
    return arr
    

def fib(n):
    if n == 0: 
        return 0
    
    if n == 1:
        return 1
    
    return fib(n-1) + fib(n-2)

print("nth fibonnaci",fib(5))


def subsets(arr):
    result = []

    def solve(i,current:list):
        # base case
        if(i == len(arr)):
            result.append(list(current))
            return
        
        current.append(arr[i])
        solve(i+1,current)

        current.pop()
        solve(i+1,current)

    solve(0,[])
    return result

print("subsets",subsets([1,2,3]))

def combination_sum(arr,k): 
    results = []

    def solve(j,current):
        current_sum = sum(current)
        if current_sum == k:
            results.append(list(current))
            return
        
        if current_sum > k:
            return
        
        if len(current) == len(arr):
            return
        
        for i in range(j,len(arr)):
            if current_sum + arr[i] <= k:
                current.append(arr[i])
                solve(i,current)
                current.pop()
                
    solve(0,[])

    return results

print("c_sum",combination_sum([2,3,6,7],7))


def permutation(arr): 
    results = []
    used = len(arr) * [False]

    def solve(current):
        if len(current) == len(arr):
            results.append(list(current))
            return


        for i in range(len(arr)):
            if used[i] == True:
                continue

            used[i] = True
            current.append(arr[i])

            solve(current)

            current.pop()
            used[i] = False

    
    solve([])

    return results


print("permutation",permutation([1,2,3]))


