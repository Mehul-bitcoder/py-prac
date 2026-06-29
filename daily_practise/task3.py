# Recursion Template:


def mul(n):
    if n == 0:
        return 1
   
    return n * mul(n-1)
    
    
# print("sum",mul(4))


def fib(n):
    if n == 0:
        return 0
    
    if n == 1:
        return 1
    
    return fib(n-1) + fib(n-2)
    
print(fib(6))


def ways(n):
    if n == 0:
        return 1
    
    if n == 1:
        return 1
    
    return ways(n-1) + ways(n-2)
    
print("ways", ways(1))


# ═══════════════════════════════════════════════════════════
# PATTERN 1: SUBSETS - "Show me ALL possible groups"
# ═══════════════════════════════════════════════════════════
# Key trait: NO fixed size, ALL paths are valid
# Base cases: 1 (only success - reached end)
# Decision: Include OR Exclude each element
# ═══════════════════════════════════════════════════════════

def subsets(nums:list):
    result = []

    def solve(i, current:list):
        # BASE CASE (SUCCESS): Reached end - every path is valid!
        if i == len(nums):
            result.append(list(current))  # Save this subset
            return
        
        # CHOICE 1: Include nums[i]
        current.append(nums[i])
        solve(i+1, current)
        
        # BACKTRACK: Undo the choice
        current.pop()
        
        # CHOICE 2: Exclude nums[i]
        solve(i+1, current)

    solve(0, [])
    print(result)

subsets([1,2])


# ═══════════════════════════════════════════════════════════
# PATTERN 2: COMBINATIONS - "Give me groups of EXACTLY k size"
# ═══════════════════════════════════════════════════════════
# Key trait: FIXED size requirement (k=2 here)
# Base cases: 2 (success when size==k, failure when out of elements)
# Decision: Include OR Exclude each element
# ═══════════════════════════════════════════════════════════

def combinations(nums:list):
    result = []

    def solve(i, current:list):
        # BASE CASE 1 (SUCCESS): Got exactly 2 elements - TARGET HIT!
        if len(current) == 2:
            result.append(list(current))
            return
        
        # BASE CASE 2 (FAILURE): Ran out of elements - can't reach target
        if i == len(nums):
            return
        
        # CHOICE 1: Include nums[i]
        current.append(nums[i])
        solve(i+1, current)
        
        # BACKTRACK: Undo the choice
        current.pop()

        # CHOICE 2: Exclude nums[i]
        solve(i+1, current)

    solve(0, [])
    return result

print("comb",combinations([1,2,3]))
        
# ═══════════════════════════════════════════════════════════
# PATTERN 3: PERMUTATIONS - "Show me all ARRANGEMENTS (order matters)"
# ═══════════════════════════════════════════════════════════
# Key trait: ORDER matters! [1,2,3] ≠ [3,2,1]
# Base cases: 1 (success when all elements used)
# Decision: Pick ANY unused element (LOOP, not binary include/exclude)
# Extra: Need 'used' array to track what's already in current path
# ═══════════════════════════════════════════════════════════

def permutation(nums:list):
    result = []
    used = [False] * len(nums)  # Track which elements are in current path
    
    def solve(current: list):
        # BASE CASE (SUCCESS): Used all elements - arrangement complete!
        if len(current) == len(nums):
            result.append(list(current))
            return
        
        # LOOP through ALL elements (not i+1 like combinations!)
        # Because we can pick ANY unused element at ANY position
        for i in range(len(nums)):
            if used[i]:
                continue  # Skip if already in current path
            
            # CHOOSE: Mark as used and add to path
            used[i] = True
            current.append(nums[i])
            
            # RECURSE: Continue building this arrangement
            solve(current)
            
            # BACKTRACK: Undo this choice
            current.pop()
            used[i] = False
    
    solve([])
    return result


print("permut",permutation([1,2,3]))


# ═══════════════════════════════════════════════════════════
# TRACED PERMUTATION - See every step of the recursion
# ═══════════════════════════════════════════════════════════

def permutation_traced(nums: list):
    result = []
    used = [False] * len(nums)

    def solve(current: list, depth: int):
        indent = "  " * depth
        print(f"{indent}→ solve called | current={current} | used={used}")

        if len(current) == len(nums):
            print(f"{indent}  ✔ BASE CASE HIT → saving {current}")
            result.append(list(current))
            return

        for i in range(len(nums)):
            if used[i]:
                print(f"{indent}  ✗ skip i={i} (nums[{i}]={nums[i]}) — already used")
                continue

            print(f"{indent}  CHOOSE i={i} (nums[{i}]={nums[i]}) → current becomes {current + [nums[i]]}")
            used[i] = True
            current.append(nums[i])

            solve(current, depth + 1)

            current.pop()
            used[i] = False
            print(f"{indent}  BACKTRACK i={i} (nums[{i}]={nums[i]}) → current restored to {current}")

    solve([], 0)
    print("\nFinal result:", result)

print("\n" + "="*60)
print("TRACED PERMUTATION of [1, 2, 3]")
print("="*60 + "\n")
permutation_traced([1, 2, 3])