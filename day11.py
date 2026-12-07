class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        arr = list(hamsters)
        count = 0
        n = len(arr)

        for i in range(n):
            if arr[i] == 'H':

                if i > 0 and arr[i - 1] == 'B':
                    continue

                elif i < n - 1 and arr[i + 1] == '.':
                    arr[i + 1] = 'B'
                    count += 1

                elif i > 0 and arr[i - 1] == '.':
                    arr[i - 1] = 'B'
                    count += 1

                else:
                    return -1

        return count