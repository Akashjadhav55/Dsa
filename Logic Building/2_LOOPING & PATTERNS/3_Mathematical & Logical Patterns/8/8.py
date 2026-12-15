# Q8: Check if a number is a strong number (sum of factorials of digits = number).
# Input: An integer
# Output: "Strong Number" or "Not a Strong Number"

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


n = int(input())
original = n
total = 0
while n != 0:
    digit = n % 10
    fact = 1
    for i in range(1, digit + 1):
        fact *= i
    total += fact
    n //= 10
if total == original:
    print("Strong Number")
else:
    print("Not a Strong Number")
