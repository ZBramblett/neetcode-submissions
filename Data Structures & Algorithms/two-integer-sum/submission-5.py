class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        numsMap = {}
        for i, num in enumerate(nums):
            if num not in numsMap:
                numsMap[num] = [i]
            else:
                numsMap[num].append(i)

        for i, num in enumerate(nums):
            newTarget = target - num

            if newTarget in numsMap:
                if i == numsMap[newTarget][0] and len(numsMap[newTarget]) > 1:
                    return [i, numsMap[newTarget][1]]
                if i == numsMap[newTarget][0]:
                    continue
                return [i, numsMap[newTarget][0]]
            

