# 🎯 Recursion Mastery Guide - Remember for Life

## The ONE Mental Model That Rules Them All

Think of recursion as **making choices at each step**, like walking through a garden with forks in the path:
- At each fork: you make a choice
- Each choice leads to more forks
- Eventually you reach the end (base case)
- You collect flowers (answers) along the way

**The ONLY things that change between patterns:**
1. What choices you can make at each fork
2. When you collect the flower (when is answer complete)
3. What you do after collecting (continue or stop)

---

## 🎭 The 3 Core Patterns (Theater Analogy)

### Pattern 1: SUBSETS (The "Everyone Gets a Role" Pattern)
**Theater Rule:** Every actor either performs or sits out. Both are valid.

```
Question: "Show me ALL possible groups (including empty)"
Decision at each step: Include this element OR exclude it
When to save: At the END (every path is valid)
```

**Mental Trigger:**
- Words: "all subsets", "power set", "all combinations including empty"
- Key insight: **No fixed size requirement**

**Template:**
```python
def subsets(nums):
    result = []
    
    def solve(i, current):
        # BASE CASE: Reached end of array
        if i == len(nums):
            result.append(list(current))  # Every path is valid!
            return
        
        # CHOICE 1: Include nums[i]
        current.append(nums[i])
        solve(i+1, current)
        current.pop()  # Undo
        
        # CHOICE 2: Exclude nums[i]
        solve(i+1, current)
    
    solve(0, [])
    return result
```

**Why 1 base case?**
Because every path to the end is a valid answer. No failures.

---

### Pattern 2: COMBINATIONS (The "Team Selection" Pattern)
**Theater Rule:** We need EXACTLY k actors. Not more, not less.

```
Question: "Give me groups of EXACTLY k elements"
Decision at each step: Include this element OR exclude it
When to save: When size == k (SUCCESS)
When to stop: Ran out of elements (FAILURE)
```

**Mental Trigger:**
- Words: "choose k items", "n choose k", "pairs", "teams of size 3"
- Key insight: **Fixed size requirement**

**Template:**
```python
def combinations(nums, k):
    result = []
    
    def solve(i, current):
        # BASE CASE 1: SUCCESS - Got exactly k elements
        if len(current) == k:
            result.append(list(current))
            return
        
        # BASE CASE 2: FAILURE - Ran out of elements
        if i == len(nums):
            return
        
        # CHOICE 1: Include nums[i]
        current.append(nums[i])
        solve(i+1, current)
        current.pop()  # Undo
        
        # CHOICE 2: Exclude nums[i]
        solve(i+1, current)
    
    solve(0, [])
    return result
```

**Why 2 base cases?**
- Success: "We hit the target size!"
- Failure: "We can't hit the target anymore, abort this path"

---

### Pattern 3: PERMUTATIONS (The "Lineup Order" Pattern)
**Theater Rule:** Every actor must perform, but ORDER matters.

```
Question: "Show me all ARRANGEMENTS (order matters)"
Decision at each step: Pick ANY unused element
When to save: When we've used all elements
```

**Mental Trigger:**
- Words: "arrangements", "orderings", "all ways to arrange"
- Key insight: **Same elements, different order = different answer**

**Template:**
```python
def permutations(nums):
    result = []
    used = [False] * len(nums)
    
    def solve(current):
        # BASE CASE: Used all elements
        if len(current) == len(nums):
            result.append(list(current))
            return
        
        # LOOP through ALL elements (not i+1 like combinations!)
        for i in range(len(nums)):
            if used[i]:
                continue  # Already used in this path
            
            # Choose nums[i]
            used[i] = True
            current.append(nums[i])
            
            solve(current)
            
            # Undo
            current.pop()
            used[i] = False
    
    solve([])
    return result
```

**Why different structure?**
Because we don't go through array left-to-right. We can pick ANY position at ANY time.

---

## 🔑 The Decision Tree (How to Choose Pattern)

```
START: Look at the problem
    |
    ├─ Does ORDER matter?
    |   ├─ YES → PERMUTATIONS
    |   |   (e.g., [1,2,3] and [3,2,1] are different)
    |   |
    |   └─ NO → Continue...
    |
    ├─ Is there a FIXED SIZE requirement?
    |   ├─ YES (e.g., "choose exactly k") → COMBINATIONS
    |   |
    |   └─ NO (all possible sizes) → SUBSETS
```

---

## 🧠 Pattern Recognition Cheat Sheet

| Problem Says... | Pattern | Why |
|----------------|---------|-----|
| "All subsets" | SUBSETS | Every size is valid |
| "Power set" | SUBSETS | All possible groups |
| "Choose k items" | COMBINATIONS | Fixed size k |
| "Pairs/triples" | COMBINATIONS | Fixed size 2/3 |
| "All arrangements" | PERMUTATIONS | Order matters |
| "All orderings" | PERMUTATIONS | Order matters |
| "Schedule tasks" | PERMUTATIONS | Order matters |

---

## 🎨 Visual Comparison (nums = [1,2])

### SUBSETS Tree:
```
                    []
           /                  \
      include 1           exclude 1
         [1]                   []
      /      \              /      \
   incl 2  excl 2      incl 2   excl 2
   [1,2]    [1]        [2]        []

Results: [[], [1], [2], [1,2]]  ← All 4 paths valid
```

### COMBINATIONS (k=2) Tree:
```
                    []
           /                  \
      include 1           exclude 1
         [1]                   []
      /      \              /      \
   incl 2  excl 2      incl 2   excl 2
   [1,2] ✓  [1] ✗      [2] ✗      [] ✗

Results: [[1,2]]  ← Only size-2 paths valid
```

### PERMUTATIONS Tree:
```
                    []
              /           \
          pick 1        pick 2
           [1]            [2]
            |              |
         pick 2         pick 1
          [1,2]          [2,1]

Results: [[1,2], [2,1]]  ← Order matters!
```

---

## 💡 The Master Framework (Works for ALL 3)

Every backtracking problem has these components:

```python
def pattern_name(nums):
    result = []
    # Optional: tracking array (used[] for permutations)
    
    def solve(state_variables):
        # 1. BASE CASES (when to stop)
        #    - Success: save answer
        #    - Failure: return without saving
        
        # 2. MAKE CHOICES
        #    - For subsets/combinations: include/exclude current
        #    - For permutations: try all unused elements
        
        # 3. RECURSE (explore that choice)
        
        # 4. UNDO (backtrack to try next choice)
    
    solve(initial_state)
    return result
```

---

## 🎯 How to Remember Without Memorizing

### Use the "Garden Path" Mental Model:

1. **SUBSETS** = "Explore every path, collect all endpoints"
   - Like taking photos at every spot in a garden
   - 1 base case (end of garden)

2. **COMBINATIONS** = "Only collect when you have exactly k flowers"
   - Like needing full bouquet to enter competition
   - 2 base cases (got k flowers ✓, ran out of garden ✗)

3. **PERMUTATIONS** = "Same flowers, different arrangements"
   - Like arranging flowers in a vase
   - Need ALL flowers, but order matters
   - Use a "used" checklist

---

## 🚀 Practice Strategy

### Stage 1: Recognition (Day 1-3)
Read 10 problems. For each, ONLY answer:
- "Does order matter?"
- "Fixed size or all sizes?"
- "Which pattern?"

### Stage 2: Template (Day 4-7)
Write the base template from memory. Don't solve problems yet.

### Stage 3: Application (Day 8+)
Solve real problems, but:
1. Identify pattern FIRST
2. Write base template
3. Adjust for specific problem

---

## 🔥 Advanced Insights (When You're Ready)

### Optimization Trick for Combinations:
```python
# Add this check to prune early:
if len(current) + (len(nums) - i) < k:
    return  # Not enough elements left
```

### When Problems Combine Patterns:
- "All permutations of k elements" = Combinations + Permutations
- Start with combinations to pick k, then permute those k

---

## 📝 Quick Reference Card

```
┌─────────────────────────────────────────────────┐
│ PATTERN PICKER                                  │
├─────────────────────────────────────────────────┤
│ Order matters? → PERMUTATIONS                   │
│ Fixed size k?  → COMBINATIONS (2 base cases)    │
│ All sizes?     → SUBSETS (1 base case)          │
└─────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────┐
│ BASE CASES                                      │
├─────────────────────────────────────────────────┤
│ SUBSETS:       i == len(nums) → save            │
│ COMBINATIONS:  len == k → save                  │
│                i == len(nums) → return          │
│ PERMUTATIONS:  len == len(nums) → save          │
└─────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────┐
│ CHOICE STRUCTURE                                │
├─────────────────────────────────────────────────┤
│ SUBSETS/COMBINATIONS:                           │
│   - Include current element                     │
│   - Exclude current element                     │
│                                                 │
│ PERMUTATIONS:                                   │
│   - Loop through ALL elements                   │
│   - Pick each unused one                        │
└─────────────────────────────────────────────────┘
```

---

## 🎓 The Ultimate Memory Trick

Remember this sentence:

**"Subsets grab Everything, Combinations are Choosy, Permutations care about Position"**

- **S**ubsets = **E**verything (all paths valid)
- **C**ombinations = **C**hoosy (exactly k)
- **P**ermutations = **P**osition (order matters)

---

## ⚡ Common Mistakes to Avoid

| Mistake | Why it happens | Fix |
|---------|---------------|-----|
| Forgetting `list(current)` | Python passes by reference | Always copy when saving |
| Forgetting to backtrack | Leaves previous choice in array | Always `pop()` after recursion |
| Wrong loop range in perms | Using `i+1` instead of `0` | Permutations check ALL elements |
| Missing failure base case in combinations | Only checked success | Need both success AND failure |

---

## 🏆 Final Wisdom

**You don't memorize patterns. You understand the QUESTIONS they answer:**

- "Show me ALL possibilities" → Subsets
- "Show me possibilities of SIZE k" → Combinations  
- "Show me all ORDERS" → Permutations

Once you see the question type, the pattern follows naturally.

**Practice this mental shortcut:**
1. Read problem
2. Ask: "All? Size k? Order?"
3. Pick pattern
4. Code template
5. Adjust for specifics

You've got this! 🚀
