# Two Pointers — Skill File

## What it is
Two index variables (`left`/`right`, or `i`/`j`) scanning the same array, typically from opposite ends inward. Used when a brute-force O(n²) pair comparison can be collapsed to O(n) by exploiting sort order: on a sorted array, every move of L rightward increases the sum, every move of R leftward decreases it — so each frame eliminates a whole direction. Canonical problems: Two Sum II, 3Sum, Container With Most Water, Trapping Rain Water.

For 3Sum specifically, the pattern runs inside an outer loop that fixes one element `i`, reducing the 3-pointer O(n³) problem to O(n²): fix `i`, sweep `L`/`R` inward in O(n).

## Visual convention
Render the array using `skills/ds/array.md` conventions (boxes, index labels above, pointer labels below).

- `i` — anchor: blue cell (`--color-background-info`), label `i` in blue below cell.
- `L` — left pointer: green cell (`--color-background-success`), label `L` in green below cell.
- `R` — right pointer: amber/orange cell (`--color-background-warning`), label `R` in amber below cell.
- When the current pair produces a zero-sum match: colour both L and R cells green (`.af`), caption "✓ Found!".
- When a duplicate outer-loop index is skipped: grey out that cell (`opacity: 0.35`), no pointer label.
- When L/R are skipped for duplicate avoidance: show a separate frame with new positions, caption "Skip duplicate L/R values. L: old→new, R: old→new."
- Decision label: shown in the step panel below the array, coloured by outcome:
  - `sum < 0 → move L right →` (blue panel)
  - `sum > 0 → ← move R left` (amber panel)
  - `✓ Found! → record triplet` (green panel)
  - `Done!` (green panel)

## Animation rules
- **Frame 0:** sorted array, no pointers — caption: "Sorted: [values]. Starting two-pointer search."
- **Each outer-loop iteration start:** caption "Fix i=X (value V). Set L=X+1, R=n-1. Need two values summing to −V."
- **Each inner frame:** current i/L/R positions shown → sum displayed in the monospace line above the panel → decision caption appears → positions in the *next* frame reflect the move.
- **Never move both L and R in the same frame.** One pointer move per frame.
- **Found frame:** both L and R turn green; caption "✓ Found! a + b + c = 0 → record [a, b, c]."
- **Duplicate skip:** one separate frame per skip event — do not collapse multiple skips into one jump.
- **i duplicate skip:** fade the cell, caption "i=X: value V same as previous — skip to avoid duplicate triplets."
- **Final frame:** caption "Done! Found N unique triplets: [list]."

## Algorithmic template (include in lesson code tab)

```python
def threeSum(nums):
    nums.sort()
    result = []
    for i in range(len(nums) - 2):
        if i > 0 and nums[i] == nums[i - 1]:
            continue                          # skip outer dup
        L, R = i + 1, len(nums) - 1
        while L < R:
            s = nums[i] + nums[L] + nums[R]
            if s == 0:
                result.append([nums[i], nums[L], nums[R]])
                while L < R and nums[L] == nums[L + 1]: L += 1  # skip L dup
                while L < R and nums[R] == nums[R - 1]: R -= 1  # skip R dup
                L += 1; R -= 1
            elif s < 0:
                L += 1
            else:
                R -= 1
    return result
```

## Common pitfalls
- Forgetting that the array **must be sorted first** — the animated dry run must show the sort step as frame 0 before any pointer is placed.
- Animating both pointers moving in the same frame — always one move per frame.
- Not showing the outer-loop duplicate skip (`if i > 0 and nums[i] == nums[i-1]`) — this is a key correctness step and must appear in the animation.
- Labelling the pointer with the index value (e.g. `1`) instead of the variable name (`L`) — breaks comprehension when the pointer jumps non-consecutively.
- Swapping the L/R duplicate-skip loops and the final `L += 1; R -= 1` — the skips must run *before* the final squeeze, or you'll skip past valid pairs.
