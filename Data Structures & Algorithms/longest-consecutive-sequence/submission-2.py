class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # no need to preserve order (can sort first to have all possible numbers that can come before an element be part of a consecutive sequence)
        # use a hashmap to keep track of longest sequence per element seen
        # if element - 1 has been seen, then we know element must add to the sequence
        # thus longest sequence becomes seen[element - 1] + 1 for seen[element]
        # if element - 1 has not been seen, then we know element must be the start of a new sequence, thus add (element, 1) to hashmap
        # keep track of longest length using dist
        sorted_nums = sorted(nums)
        dist = 0
        prev_seqs = {}
        for num in sorted_nums:
            if num - 1 not in prev_seqs:
                prev_seqs[num] = 1
            else:
                prev_seqs[num] = prev_seqs[num - 1] + 1
            dist = max(dist, prev_seqs[num])
        
        return dist

        