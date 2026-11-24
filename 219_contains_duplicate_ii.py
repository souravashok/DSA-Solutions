"""
Problem: 219. Contains Duplicate II
Difficulty: Easy
URL: https://leetcode.com/problems/contains-duplicate-ii/

Description:
Given an integer array nums and an integer k, return true if there are two distinct indices i and j in the array such that nums[i] == nums[j] and abs(i - j) <= k.

Time Complexity: O(N) - Single pass through the array with a sliding window.
Space Complexity: O(min(N, k)) - Set holds at most k elements in the active window.
"""
class Solution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:
        window = set()
        l=0
        for r in range (len(nums)):
            if r-l>k :
                window.remove(nums[l])
                l+=1
            if nums[r] in window :
                return True
            window.add(nums[r])
        return False
