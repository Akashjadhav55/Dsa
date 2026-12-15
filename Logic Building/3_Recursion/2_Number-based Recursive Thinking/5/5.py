# Q5: Find GCD (HCF) of two numbers using Euclid's algorithm recursively.
# Input: Two integers
# Output: GCD of the two numbers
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



def gcd(a, b):
    if b == 0:
        return a
    return gcd(b, a % b)

a, b = map(int, input().split())
print(gcd(a, b))
