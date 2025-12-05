from typing import List


class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        if not nums:
            return 0

        k = 1  # índice donde colocamos el próximo valor único

        for i in range(1, len(nums)):
            if nums[i] != nums[i - 1]:  # si encontramos un nuevo valor único
                nums[k] = nums[i]  # lo movemos a la posición k
                k += 1

        return k

    @staticmethod
    def removeDuplicates2(nums: List[int]) -> int:
        i=0
        for num in nums:
            if i<2 or num != nums[i-2]:
                nums[i] = num
                i+=1
        return i

    def majorityElement(self, nums: List[int]) -> int:
        return_dict = {}
        for item in nums:
            if not return_dict.get(item):
                return_dict[item] = 1
            else:
                return_dict[item] += 1
        return max(return_dict, key=return_dict.get)

if __name__ == "__main__":
    sol = Solution()
    print(sol.majorityElement([0,0,1,1,1,1,2,3,3]))