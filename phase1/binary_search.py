def binarySearch(A, target):
    low = 0
    high = len(A) - 1
    steps = 0
    while low <= high:
        mid = (low + high) // 2
        if A[mid] < target:
            low = mid + 1
            steps += 1
        elif A[mid] > target:
            high = mid - 1
            steps += 1
        elif A[mid] == target:
            steps += 1
            print("Total steps for this answer are: " + str(steps))
            return mid
    print("Total steps for this answer are: " + str(steps))    
    return -1

if __name__ == "__main__":
    for n in [16, 1000, 1024]:
        print("n = " + str(n))
        binarySearch(list(range(n)), n)
