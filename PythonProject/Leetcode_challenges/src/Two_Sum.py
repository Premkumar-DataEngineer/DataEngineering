class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        actual_indexes=[]
        correct_indexes=[]
        for i in range(0,len(nums)):
            if nums[i] == target:
                actual_indexes.append(i)

        for i in range(0, (len(nums) - 1)):
            first_total = nums[i]
            first_indices = []
            first_indices.append(i)
            if nums[i] == target:
                correct_indexes = [i]
                break
            else:
                for j in range(i + 1, (len(nums))):
                    second_indices = []
                    second_indices.append(i)
                    first_total = first_total + nums[j]
                    if first_total <= target:
                        first_indices.append(j)
                    second_indices.append(j)
                    second_total = sum(nums[a] for a in second_indices)
                    if second_total == target:
                        correct_indexes = second_indices
                        break
                    elif first_total == target:
                        correct_indexes = first_indices
                        break
                    else:
                        second_indices.clear()

        return list(set(actual_indexes) | set(correct_indexes))


sol=Solution()
print(sol.twoSum(nums=[0,4,3,0,7], target=7))
