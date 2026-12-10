"""
Problem: 217. Contains Duplicate
Difficulty: Easy
URL: https://leetcode.com/problems/contains-duplicate/

Description:
Given an integer array nums, return true if any value appears at least twice in the array, and return false if every element is distinct.

Time Complexity: O(N) - Single pass through the array with O(1) average-case hash set lookups.
Space Complexity: O(N) - Hash set stores up to N unique elements in the worst case.
"""

class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        hashset = set()
        for i in nums:
            if i in hashset:
                return True
            hashset.add(i)
        return False
