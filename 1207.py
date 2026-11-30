class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:
        freq = {}
        check = {}

        for i in range(len(arr)):
            if arr[i] in freq:
                freq[arr[i]] += 1
            else:
                freq[arr[i]] = 1

        for i in freq:
            if freq[i] in check:
                return False
            else:
                check[freq[i]] = 1

        return True