class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        # Binary Search
        LIS = []

        for num in nums:
            if not LIS or num > LIS[-1]:
                LIS.append(num)
                continue
            
            # Replace the value in LIS >= num with num
            else:
                l, r = 0, len(LIS)

                while l < r:
                    mid = (l + r) // 2

                    if num == LIS[mid]:
                        l = mid
                        break
                    
                    if num > LIS[mid]:
                        l = mid + 1
                    else:
                        r = mid
                
                LIS[l] = num

        return len(LIS)

        # Time: O(n log(n))
        # Space: O(n)