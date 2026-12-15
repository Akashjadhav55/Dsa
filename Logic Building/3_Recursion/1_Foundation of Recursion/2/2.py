# Q2: Print numbers from n down to 1 using recursion.
# Input: An integer n
# Output: Numbers n to 1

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


# def print_n_to_1(n):
#     if n == 0:
#         return
#     print(n, end=" ")
#     print_n_to_1(n - 1)

# n = int(input())
# print_n_to_1(n)



num = [3, 1, 4, 1 ]
n = len(num)

def sum(num,n):
    if n == 0:
        return 0;
    return num[n-1] + sum(num,n-1)


print(sum(num, n))

'''

sum(1)
    return sum(0) 
sum(2)
    return sum(1) + 3    return 0 + 3
sum(3)
    return sum(2) + 1      return 3 + 1
sum(4)
    return sum(3) + 4    return 4 + 4
sum(5)
    return sum(4) + 1    return 8 + 1

'''



# EXAMPLE - []-->0, [3]-->3, [3,1]--->4, [3,1,4]--->8, [3,1,4,1]--->9
#
#  Smallest - [] --> 0
# 
# Smaller - 
# 
# Recursive - 