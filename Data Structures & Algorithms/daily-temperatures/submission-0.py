class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        # n = len(temperatures)
        # result  = []

        # for i in range(n):
        #     count = 1
        #     j = i+1

        #     while j < n:
        #         if temperatures[j] > temperatures[i]:
        #             break
        #         j += 1
        #         count += 1
        #     count = 0 if j == n else count
        #     result.append(count)


        # return result

        n = len(temperatures)
        res = [0] * n
        stack = [] #( temperature, index)

        for i, t in enumerate(temperatures):
            while stack and stack[-1][0] < t:
                stemp, sindex = stack.pop()
                res[sindex] = i - sindex
            stack.append((t,i))

        return res

        


        

