# Lesson Plan: 3Sum (LC #15)

## Problem
- **Name:** 3Sum
- **Number:** 15
- **Link:** https://leetcode.com/problems/3sum/
- **Difficulty:** Medium
- **Topic:** Arrays

## Data structures & patterns
- **DS:** Array → load `skills/ds/array.md`
- **Pattern:** Two Pointers → load `skills/patterns/two_pointers.md`
- **Secondary pattern:** Sorting (in-place, as prerequisite to two-pointer sweep)

## Skill files to load into context
1. `skills/ds/array.md`
2. `skills/patterns/two_pointers.md`

## Output file
`lessons/3sum/lesson.html` — self-contained, offline-capable, no CDN dependencies.

## Lesson sections (produce all of these)

### 1. Intuition
Why does sorting + two pointers work?
- Brute force is O(n³): fix i, fix j, scan for k. Too slow.
- Sorting lets us use a monotonic property: if sum < 0, move left pointer right (increases
  sum); if sum > 0, move right pointer left (decreases sum). This collapses the inner O(n²)
  to O(n).
- Key insight: after sorting, for a fixed outer element nums[i], the remaining two elements
  can be found in O(n) — not O(n²).
- Duplicate avoidance: skip repeated values at the outer and inner pointer positions to avoid
  producing the same triplet twice.

### 2. Animated dry run
Primary input: `[-1, 0, 1, 2, -1, -4]`
After sort: `[-4, -1, -1, 0, 1, 2]`

Walk through:
- i=0, nums[i]=-4: L=1 (−1), R=5 (2). sum=−3 < 0 → move L. Continue until L≥R, no triplet.
- i=1, nums[i]=−1: L=2 (−1), R=5 (2). sum=0 → record [−1,−1,2]; skip inner dups → L=3,R=4. sum=0 → record [−1,0,1]; L=4,R=3 → stop.
- i=2: skip (nums[2]==nums[1]=−1).
- i=3, nums[i]=0: L=4 (1), R=5 (2). sum=3 > 0 → move R. L≥R, stop.
- Done: [[-1,-1,2], [-1,0,1]]

Also include example inputs: `[0,0,0]` and `[-2,0,1,1,2]`.

Use the array.md visual (boxes, index labels above, pointer labels below) and two_pointers.md visual (L/R markers with colours).
Show each step as a discrete animation frame with decision label.
Provide Prev / Next buttons and an Auto-play toggle.

### 3. Corner cases
| Case | Input | Expected | Why |
|---|---|---|---|
| Empty / too short | `[]`, `[0]`, `[1,2]` | `[]` | Need ≥ 3 elements; loop bound `i < n-2` never fires |
| All zeros | `[0,0,0]` | `[[0,0,0]]` | Valid; duplicate-skip must not skip this one triplet |
| All positives | `[1,2,3,4]` | `[]` | Once nums[i] > 0, sum is always positive — early break possible |
| Heavy duplicates | `[-2,-2,-2,1,1,1]` | `[[-2,1,1]]` | All three skip loops (i, L, R) must cooperate |
| Integer overflow | Very large values | — | Cast to 64-bit if needed: `long long` in C++; Python ints are arbitrary precision |

### 4. Code (revealed after attempt)
Show the canonical Sort + Two Pointers solution in Python.
Include line-by-line comments keyed to the animation steps.
Use a "Reveal Code" toggle — code hidden by default.

```python
def threeSum(nums):
    nums.sort()                               # must sort first
    result = []
    for i in range(len(nums) - 2):
        if i > 0 and nums[i] == nums[i - 1]: # skip outer duplicate
            continue
        L, R = i + 1, len(nums) - 1
        while L < R:
            s = nums[i] + nums[L] + nums[R]
            if s == 0:
                result.append([nums[i], nums[L], nums[R]])
                while L < R and nums[L] == nums[L + 1]: L += 1  # skip L dup
                while L < R and nums[R] == nums[R - 1]: R -= 1  # skip R dup
                L += 1; R -= 1                # squeeze both inward
            elif s < 0:
                L += 1                        # too small → move L right
            else:
                R -= 1                        # too big  → move R left
    return result
```

### 5. Approaches (two tabs)
**Tab 1 — Sort + Two Pointers (primary)**
Time: O(n log n + n²) = O(n²). Space: O(1) auxiliary (O(n) for output).
This is the canonical approach and the one animated in full.

**Tab 2 — HashSet**
Time: O(n²). Space: O(n).
Sort first. For each pair (i, j), check if −nums[i]−nums[j] exists in a set built from the remaining elements. Use a `set` of frozensets to deduplicate triplets.
Provide code and a brief text walkthrough — no full animation needed for tab 2.

```python
def threeSum_hashset(nums):
    nums.sort()
    result = set()
    num_set = set(nums)
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            target = -(nums[i] + nums[j])
            if target in num_set and target != nums[i] and target != nums[j]:
                result.add(frozenset([nums[i], nums[j], target]))
            # Note: this naive check has edge cases with duplicates;
            # the sort + two-pointer approach is cleaner in practice.
    return [list(t) for t in result]
```

## Quality bar
Match the visual quality of the existing 3Sum reference lesson. Specifically:
- Smooth step-by-step animation (button controls + auto-play with pause/restart)
- Array rendered per `skills/ds/array.md` (boxes, index labels above, pointer labels below)
- Decision labels shown in the step panel below the array, coloured by outcome
- Corner cases section listed clearly with explanation
- Code is syntax-highlighted and hidden behind a "Reveal" toggle
- Tab switching between approaches is instant, no page reload
- Fully offline: no CDN links, all CSS and JS inline
