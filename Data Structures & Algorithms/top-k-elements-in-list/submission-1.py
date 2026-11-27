from collections import Counter
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = Counter(nums)
        k_most_freq_items = count.most_common(k)

        return [item[0] for item in k_most_freq_items]
