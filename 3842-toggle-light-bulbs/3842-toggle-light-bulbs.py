class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        if not bulbs:
            return []
        if len(bulbs)==1:
            return bulbs
        bulbs.sort()
        lis=[]
        for i in range(len(bulbs)):
            if bulbs[i] not in lis:
                lis.append(bulbs[i])
            else:
                lis.remove(bulbs[i])
        
        return lis
