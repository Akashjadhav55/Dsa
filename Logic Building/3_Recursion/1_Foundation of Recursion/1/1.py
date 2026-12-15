# Q1: Print numbers from 1 to n using recursion.
# Input: An integer n
# Output: Numbers 1 to n

# ════════════════════════════════════════════════════════════════════════════
# 🧠 PROBLEM SOLVING TEMPLATE  — fill this before & after writing code
# ════════════════════════════════════════════════════════════════════════════
#
# ── 1. UNDERSTAND (before touching keyboard) ────────────────────────────────
# Q: What is the problem actually asking?
#    A:
# Q: What is the input type & format?
#    A:
# Q: What is the expected output?
#    A:
# Q: Any constraints? (size, range, time limit)
#    A:
#
# ── 2. THINK (plan before coding) ───────────────────────────────────────────
# Q: What is my brute force approach?
#    A:
# Q: Can I do better? What pattern does this follow?
#    A:  (loop / recursion / two-pointer / sliding window / etc.)
# Q: What data structure fits best here?
#    A:
#
# ── 3. EDGE CASES (what can break my logic) ─────────────────────────────────
# □ Empty / None / Zero      →
# □ Negative numbers         →
# □ Single element           →
# □ Very large input         →
# □ All same values          →
# □ Already in desired state →
# □ Values that break core operation →
#
# ── 4. CODE (while writing) ─────────────────────────────────────────────────
# □ Base case correct?               (recursion / loop termination)
# □ Off-by-one error?                (i < n  vs  i <= n)
# □ Correct operator?                (= vs ==, // vs /)
# □ Returning correct type?          (int / float / bool / None)
# □ Modifying input while iterating? (dangerous!)
#
# ── 5. DRY RUN (trace manually before running) ──────────────────────────────
# Input:
# Expected Output:
# Trace:
#
# ── 6. AFTER CODE (optimize & reflect) ──────────────────────────────────────
# Q: Time complexity?
#    A:
# Q: Space complexity?
#    A:
# Q: Can I reduce time or space further?
#    A:
# Q: What did I learn from this problem?
#    A:
#
# ════════════════════════════════════════════════════════════════════════════



def print_1_to_n(n):
    if n == 0:
        return
    print_1_to_n(n - 1)
    print(n, end=" ")

print_1_to_n(5)


'''
        fx(0) 
            return 1
        fx(1) 
            return fx(1-1):0 = 1 
        fx(2) 
            return fx(2-1):1 = 2 

        fx(3) 
            return fx(3-1):2 = 3 

        fx(4) 
            return fx(4-1):3 = 4 

        fx(5) 
            return fx(5-1):4 = 5 

'''

# Examples ---->  n=0--->1, n=1--->2, n=2--->3, n=3--->4 n=4--->5      
# 
# Smallest ---->   n = 0 ---> 1
# 
# code ko Smaller kaise kare ----->   n-1
# 
# Recursive ---->    return n-1