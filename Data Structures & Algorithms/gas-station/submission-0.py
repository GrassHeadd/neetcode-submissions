class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        ans = -1
        for i in range(len(gas)):
            storage = 0
            print("initial storage: ", storage)
            curr_index = i 
            for j in range(len(gas)):
                print("i: ", i, "j: ", j, "storage: ", storage, "cost: ", cost[curr_index])  
                if ((storage + gas[curr_index]) >= cost[curr_index]): #if still have gas, continue

                    storage = storage - cost[curr_index] + gas[curr_index] #update storage
                    #update index
                    if (curr_index == (len(gas) - 1)):
                        curr_index = 0
                    else:
                        curr_index += 1
                    
                    if (j == len(gas) - 1):
                        ans = i
                else: 
                    print("broken lol")
                    break
   
        return ans