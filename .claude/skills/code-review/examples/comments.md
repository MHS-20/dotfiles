# Comment examples: bad → good

**Unexplained preference**
- Bad: `I'd use a for loop here.`
- Good: `needs change: Can we replace the map on line 32 with a for loop? The map's result array is never used, so it only iterates; a for loop states that intent and avoids allocating an array. Result: line 32 uses a for loop.` [LGTM ch. 6]

**Vague naming complaint**
- Bad: `Bad name.`
- Good: `needs change: Can we rename `item` to `discountEligibleItem`? In this scope `item` hides that discounts apply to it, which makes `applyDiscount()` hard to follow.` [LGTM ch. 6]

**Commanding, person-focused**
- Bad: `You should move the Vehicle class to a separate file.`
- Good: `align: Can we move `Vehicle` to its own file? Our guidelines (link) keep one public class per file, and it would make this module easier to scan.` [LGTM ch. 6]

**Unverified behavior claim**
- Bad: `This is wrong.`
- Good: `needs rework: The notification shows top-right in Chrome and Firefox, but ticket #1249 specifies bottom-right. Let's talk directly about the positioning approach; I'll summarize the outcome here.` [LGTM ch. 6]

**Unsure whether it's a bug**
- Bad: `This will crash.`
- Good: `question: What happens when `orders` is empty here? `orders[0]` on line 58 looks like it would throw. Is there a guard upstream I'm missing?`

**Out-of-scope idea**
- Bad: `It would be great to also support CSV export here.`
- Good: `levelup: (non-blocking) CSV export would fit nicely next to this. I opened #2210 so it doesn't hold up this PR.` [LGTM ch. 6, 5P "Postpone"]

**Duplication**
- Bad: one top-level comment: `There's duplication.`
- Good: a comment on each duplicated block: `needs change: These 3 lines also appear in `save()` and `update()`. Can we extract them into `validateOrder()`? Our convention is to extract logic repeated 3+ times (link).` [LGTM ch. 6]

**Praise**
- Bad: `Nice!` on every file.
- Good: `praise: Precomputing the lookup table here took load time from 40 ms to 3 ms, and it's still easy to read. TIL.` [LGTM ch. 6]

**Replying as the author: disagreeing**
- Bad: `No, my way is fine.` (then resolves the thread)
- Good: `I kept the early return because it avoids nesting three levels deep (see lines 20–45). Would a short comment explaining the guard address the readability concern? PTAL.` [SE@Google ch. 9; LGTM ch. 6]
