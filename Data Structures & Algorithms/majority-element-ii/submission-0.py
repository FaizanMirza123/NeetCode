class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        dic = {}
        siz= (len(nums)//3)
        arr=[]

        for num in nums:
            dic[num]=dic.get(num,0)+1
            
        for key,val in dic.items():
            if(val>siz):
                arr.append(key)
        return arr