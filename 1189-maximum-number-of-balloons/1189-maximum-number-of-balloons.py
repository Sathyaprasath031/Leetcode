class Solution(object):
    def maxNumberOfBalloons(self, text):
        hash={}
        st="balloon"
        for i in text:
            if i in hash:
                hash[i]+=1
            else:
                hash[i]=1
        return min(
        hash.get('b',0),
        hash.get('a',0),
        hash.get('l',0)//2,
        hash.get('o',0)//2,
        hash.get('n',0)
       )
        