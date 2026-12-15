import os
import re

NEW_TEMPLATE = """# ════════════════════════════════════════════════════════════════════════════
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

"""

base = r"c:\Users\Dell\Documents\GitHub\Dsa\Logic Building"

updated = 0
skipped = 0

for root, dirs, files in os.walk(base):
    for file in files:
        if not file.endswith(".py"):
            continue
        path = os.path.join(root, file)
        with open(path, "r", encoding="utf-8") as f:
            content = f.read()

        if "PROBLEM SOLVING TEMPLATE" in content:
            skipped += 1
            continue

        # remove old edge case block if present (from marker to next blank line after closing dashes)
        if "Edge Case Checklist" in content:
            # remove everything from the old block start to the end of the closing dashes line
            content = re.sub(
                r"\n# ─+─ Edge Case Checklist.*?# ─{10,}[^\n]*\n",
                "\n",
                content,
                flags=re.DOTALL
            )

        # insert template after the header comment lines (lines starting with #)
        lines = content.splitlines(keepends=True)
        insert_at = 0
        for i, line in enumerate(lines):
            if line.startswith("#"):
                insert_at = i + 1
            else:
                break

        lines.insert(insert_at, NEW_TEMPLATE)
        content = "".join(lines)

        with open(path, "w", encoding="utf-8") as f:
            f.write(content)
        updated += 1
        print(f"Updated: {path}")

print(f"\nDone. {updated} updated, {skipped} already had template.")
