"""
Problem: 1. Two Sum
Difficulty: Easy
URL: https://leetcode.com/problems/two-sum/

Description:
Given an array of integers nums and an integer target, return indices of the two numbers such that they add up to target.

Time Complexity: O(N) - Single pass through the array with O(1) hash map lookups.
Space Complexity: O(N) - Hash map stores up to N seen elements and their indices.
"""

class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        seen = {}
        for i, num in enumerate(nums):
            complement = target - num
            if complement in seen:
                return [seen[complement], i]
            seen[num] = i
        return []
