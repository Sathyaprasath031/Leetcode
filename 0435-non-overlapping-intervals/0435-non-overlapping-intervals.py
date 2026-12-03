class Solution(object):
    def eraseOverlapIntervals(self, intervals):
        intervals.sort(key=lambda x:x[1])
        removals=0
        prev_end=intervals[0][1]
        for start,end in intervals[1:]:
            if prev_end>start:
                removals+=1
            else:
                prev_end=end
        return removals