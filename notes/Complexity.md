For a list of n = 16, how many comparisons does linear and binary search need in the worst case?

what is binary search? ls takes an ordered array of numbers and returns targeted value relies on

indexing in python begins from 0
low = 0
high = len(arr)

assign mid as mid = (low + high) / 2

and we repeat this while low <= high

what is linear search?

goes through each number and compares against target. If target isn't found in array return -1 otherwise return position of target in array


soln

4 cuts for binary search. 16 -> 8 -> 4 -> 2 -> 1 and then also one more check to see if the final number is indeed the target number. 

For linear search our maximum is just 16, searching all numbers.

So for n = 1024 we would really not like using linear search as we have maximum 1024 numbers to check

Binary search our worst will be log_2(1024) + 1.  11 comparisons.


For non-power of two when carrying out binary search i.e. n = 1,000, round down: floor(log2(n)) + 1


