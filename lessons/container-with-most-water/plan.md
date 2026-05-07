# Lesson Plan: Container With Most Water (LC #11)

## Problem
- **Name:** Container With Most Water
- **Number:** 11
- **Link:** https://leetcode.com/problems/container-with-most-water/
- **Difficulty:** Medium
- **Topic:** Arrays

## Data structures & patterns
- **DS:** Array → load `skills/ds/array.md`
- **Pattern:** Two Pointers → load `skills/patterns/two_pointers.md`
- **Note:** No sort step. The two-pointer sweep works directly on the given order via a greedy argument.

## Skill files to load into context
1. `skills/ds/array.md`
2. `skills/patterns/two_pointers.md`

## Output file
`lessons/container-with-most-water/lesson.html` — self-contained, offline-capable, no CDN dependencies.

## Lesson sections (produce all of these)

### 1. Intuition
Why does two pointers give O(n) instead of O(n²)?

- Brute force: try every pair (i, j) — O(n²). Too slow.
- Key formula: `area = min(height[L], height[R]) * (R - L)`
- Greedy insight: the area is **limited by the shorter line**. Moving the taller line inward
  shrinks the width without any possibility of increasing the height limit — area can only
  decrease or stay the same. So we should always move the shorter line inward; it is the only
  move that has any chance of finding a larger area.
- No sorting needed. The greedy argument works on any array order.

### 2. Animated dry run
Primary input: `[1, 8, 6, 2, 5, 4, 8, 3, 7]`

Decision rule per frame:
- Compute `area = min(h[L], h[R]) * (R - L)`. Update `max_area` if larger.
- If `h[L] < h[R]`: move L right.
- If `h[L] > h[R]`: move R left.
- If `h[L] == h[R]`: move L right (convention; both are equivalent).
- Show the decision label **before** the pointer moves (per two_pointers.md animation rule).

Full walkthrough:
| Step | L (idx,h) | R (idx,h) | area | max_area | Decision |
|------|-----------|-----------|------|----------|----------|
| 0 | 0, h=1 | 8, h=7 | min(1,7)×8 = 8 | 8 | h[L]<h[R] → move L |
| 1 | 1, h=8 | 8, h=7 | min(8,7)×7 = 49 | 49 | h[L]>h[R] → move R |
| 2 | 1, h=8 | 7, h=3 | min(8,3)×6 = 18 | 49 | h[L]>h[R] → move R |
| 3 | 1, h=8 | 6, h=8 | min(8,8)×5 = 40 | 49 | h[L]==h[R] → move L |
| 4 | 2, h=6 | 6, h=8 | min(6,8)×4 = 24 | 49 | h[L]<h[R] → move L |
| 5 | 3, h=2 | 6, h=8 | min(2,8)×3 = 6 | 49 | h[L]<h[R] → move L |
| 6 | 4, h=5 | 6, h=8 | min(5,8)×2 = 10 | 49 | h[L]<h[R] → move L |
| 7 | 5, h=4 | 6, h=8 | min(4,8)×1 = 4 | 49 | h[L]<h[R] → move L |
| Done | L=6 ≥ R=6 | — | — | **49** | — |

Use the array.md visual (boxes, index labels above, pointer labels below).
Show `max_area` updating in a dedicated display element next to the array (not a "found list").
Highlight both L and R cells in green when a new max_area is found.

Also include: `[1, 1]` and `[4, 3, 2, 1, 4]` as selectable examples.

### 3. Corner cases
| Case | Input | Expected | Why |
|---|---|---|---|
| Minimum input | `[1, 1]` | `1` | Only one pair; area = min(1,1)×1 = 1 |
| All same height | `[5,5,5,5]` | `15` | Outermost pair: min(5,5)×3 = 15 |
| Monotone increasing | `[1,2,3,4,5]` | `6` | Best is not always outermost — verify |
| One very tall centre | `[1,100,1]` | `2` | Tall centre is irrelevant; outermost pair wins |
| Heavy duplicates | `[4,3,2,1,4]` | `16` | Equal-height case at step 0; move L by convention |

### 4. Code (revealed after attempt)
Show the canonical Two Pointers solution in C++.
Include line-by-line comments keyed to the animation steps.
Use a "Reveal Code" toggle — code hidden by default.

```cpp
int maxArea(vector<int>& height) {
    int L = 0, R = (int)height.size() - 1, best = 0;
    while (L < R) {
        best = max(best, min(height[L], height[R]) * (R - L));
        if (height[L] < height[R]) L++;   // shorter side left — move L right
        else                       R--;   // shorter side right (or equal) — move R left
    }
    return best;
}
```

### 5. Approaches (two tabs)
**Tab 1 — Two Pointers (primary)**
Time: O(n). Space: O(1).
This is the canonical approach, animated in full.

**Tab 2 — Brute Force (for contrast)**
Time: O(n²). Space: O(1).
Try every pair (i, j). Useful to show why it TLEs. Provide code and brief explanation — no animation.

```cpp
int maxArea_brute(vector<int>& height) {
    int best = 0, n = height.size();
    for (int i = 0; i < n; i++)
        for (int j = i + 1; j < n; j++)
            best = max(best, min(height[i], height[j]) * (j - i));
    return best;
}
```

## Quality bar
- Same visual style as `lessons/3sum/lesson.html`: background `#efede8`, near-black text `#0d0d0d`, body font 15px, C++ code only.
- Array rendered per `skills/ds/array.md`: boxes, index labels above, L/R pointer labels below.
- Decision labels on every step (move L or move R, with reason).
- `max_area` shown as a running display — updates each step. Not a "found triplets" list.
- Reveal Code toggle, two approach tabs, Prev/Next/Auto controls.
- Fully offline: no CDN links, all CSS and JS inline.
