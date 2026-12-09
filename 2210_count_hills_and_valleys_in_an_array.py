"""
Problem: 2210. Count Hills and Valleys in an Array
Difficulty: Easy
URL: https://leetcode.com/problems/count-hills-and-valleys-in-an-array/

Description:
Given a 0-indexed integer array nums, return the number of hills and valleys in nums. Adjacent indices with equal values are part of the same hill or valley.

Time Complexity: O(N) - Single pass to compress consecutive duplicates, followed by a linear scan for peaks and valleys.
Space Complexity: O(N) - Auxiliary list stores the deduplicated sequence.
"""

class Solution:
    def countHillValley(self, nums: list[int]) -> int:
        clean = [nums[0]]
        for num in nums[1:]:
            if num != clean[-1]:
                clean.append(num)
        count = 0
        for i in range(1,len(clean)-1):
            if (clean[i] > clean[i-1] and clean[i]>clean[i+1]) or (clean[i] < clean [i - 1] and clean[i] < clean [i + 1]):
                count+=1
        return count
