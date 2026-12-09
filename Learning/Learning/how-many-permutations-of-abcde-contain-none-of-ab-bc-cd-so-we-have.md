# how many permutations of ABCDE contain none of AB, BC, CD. so we have…

### Learner

how many permutations of ABCDE contain none of AB, BC, CD. so we have 6! =720 combinations. you have 4 ways of placing AB, then we have 3! ways to place rest of elements, and its the same for BC and CD so 720 - 4*3*3!. but we count ABC 3 times, with 2! combinations for rest of elements and same for BCD. so + 3*2*2!. but then we count ABCD twice, with one option for E. so 720 - 4*3*3! + 3*2*2! - 2 = 658?

### Teacher

**658 is wrong.** The inclusion–exclusion skeleton is the right one; the first break is at the very top — the string you're permuting doesn't have six symbols — and each intersection term needs its own check once the base is fixed.

### Problem

How many permutations of the five distinct letters $A, B, C, D, E$ contain none of the consecutive pairs $AB$, $BC$, and $CD$?

A pair counts as present when its two letters sit next to each other in that order (e.g. $AECDB$ contains $CD$).