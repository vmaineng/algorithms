def longest_subarray_sum(nums, target_sum):
  #receive a list of integers, and a target target_sum
  #return the length of longest subarry that returns the target
  #ex: 

  #iterate through nums, with left and right at 0
  #keep expanding window while total of window < = target_sum
  #if it == target_sum, capture the window size
  #update it for max variable


  max_window = 0
  left = 0
  right = 0
  total = 0
  
  for right in range(0, len(nums)):
    total += nums[right]

    while total  > target_sum:
      total -= nums[left]
      left += 1
    if total == target_sum:
      max_window = max(max_window, (right - left + 1) )

  return max_window if max_window != 0 else -1
      
    def longest_unique_substring(s):
  #receive a string of chars lowercase
  #return the longest unique strings
  #ex: 

  #put chars in sets
  #if char not in set
  #add, extend right
  #if char in set, move left

  unique = set()
  left = 0
  longest = 0

  for right in range(len(s)):
    if s[right] not in unique:
      unique.add(s[right])
    elif s[right] in unique:
      longest = max(longest, (right - left + 1))
      left += 1
      unique.remove(s[left])
      print(unique)
  return longest

class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        #receive a list of strings
        #return the integer representation of it
        #ex:

        #if reach integer, add to stack
        #if reach a '+', '-', '*', and '/'.
        #then pop the previous number to calculate

        stack = []
        symbols = ['+', '-', '*', '/']

        result = 0

        for char in tokens:
            if char not in symbols:
                stack.append(int(char))
            else:
                first = stack.pop()
                second = stack.pop()

                if char == "+":
                    result = first + second
                elif char == '-':
                    result = second - first
                elif char == "*":
                    result = first * second
                elif char == '/':
                    result = int(second /first)
                stack.append(result)
        return stack[0]

                    
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        #receive a head of a ll 
        #return the ll intertwined
        #ex: 

        if not head:
            return []

        nodes = []

        curr = head
        while curr:
            nodes.append(curr)
            curr = curr.next

        i = 0
        j = len(nodes)- 1

        while i < j:
            nodes[i].next = nodes[j]
            i += 1
            if i >= j:
                break
            nodes[j].next = nodes[i]
            j-=1
        nodes[i].next = None

class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        #receive a list of integers
        #return the max profit received
        #ex: [2,3,4]
        #.   buy. sell => 2

       # [10,1,5,6,7,1]
       #. b
       #. s
        # 0

        #iterate through the list of integers with sell adn buy
        #calculate the price made and keep track of max price
        
        maxProfit = 0
        buy = 0

        for sell in range(len(prices)):
            if prices[sell] < prices[buy]:
                buy = sell
            profit = prices[sell] - prices[buy]
            maxProfit = max(maxProfit, profit)

        return maxProfit
class Solution:
    def maxArea(self, heights: List[int]) -> int:
        #receive a list of integers
        #return the max heigt you can get 

        #[1,7,2,5,4,7,3,6]
        #   l             r
        #. 
        #ex: iterate through with two pointers
        #cal the width  * highest height seen
        #store as max height seen

        left = 0
        right = len(heights) - 1
        maxHeight = 0

        while left < right:
            width = right - left
            height = min(heights[right], heights[left])
            curr = height * width
            maxHeight = max(maxHeight, curr)

            if heights[left] < heights[right]:
                left += 1
            elif heights[right] < heights[left]:
                right -=1
            else:
                left += 1
                

        return maxHeight

            
class Solution:
    def twoSum(self, nums: List[int], target: int) -> bool:
        #receive a list of integers, and a target int
        #return true if pair is found, else False
        #ex:

        #left and right since it is sorted

        left = 0
        right = len(nums) - 1

        while left < right:
            if nums[left] + nums[right] == target:
                return True
            elif nums[left] + nums[right] < target:
                left += 1
            else:
                right -=1
        return False
class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        #receive a list of integers
        #return a list of lists of triplets back together
        #ex:

        #iterate through the list of nums
        #then do left and right with the vals next to it
        #if they add to 0, add as triplets into list

        nums.sort()

        result = []

        for i in range(len(nums)-2):
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            left = i +1
            right = len(nums) - 1

            while left < right:
                if nums[i] + nums[left] + nums[right] == 0:
                    result.append([nums[i], nums[left], nums[right]])
                    while left < right and nums[left] == nums[left + 1]:
                        left += 1
                    while left < right and nums[right] == nums[right - 1]:
                        right -= 1
                    left += 1
                    right -= 1
                elif nums[i] + nums[left] + nums[right] < 0:
                    left += 1
                else:
                    right -=1 
        return result

class Solution:
    def triangleNumber(self, nums: List[int]) -> int:
        # Your code goes here
        count = 0

        nums.sort()

        for i in range(len(nums)- 2):
            if i > 0 and nums[i] == nums[i-1]:
                continue
            left = 1
            right = len(nums) -1 

            while left < right:
                if nums[i] + nums[left] > nums[right] and nums[i] + nums[right] > nums[left] and nums[left] + nums[right] > nums[i]:
                    count += 1
                    left += 1
                    right -=1
                elif nums[i] + nums[left] > nums[right] and nums[i] + nums[right] > nums[left] and nums[left] + nums[right] > nums[i]:
                




        return count


class Solution:
    def triangleNumber(self, nums: List[int]) -> int:
        nums.sort()

        count = 0

        for i in range(len(nums) - 1, -1, -1): 
            left = 0
            right = i - 1

            while left < right:
                if nums[left] + nums[right] > nums[i]:
                    count += right - left
                    right -=1
                else:
                    left += 1
        return count

class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        #receive a list of integers
        #return a list where all 0's are pushed to the end
        #ex: 

        #use i and j (right)
        
        #check if j is 0, then move it down
        #else check if i is 0, swap it with j's position
        
        i = 0
        j = len(nums) - 1

        while i < j:
            if nums[j] == 0:
                j -=1
            elif nums[i] == 0 and nums[j] != 0:
               nums[i], nums[j] = nums[j], nums[i]
               j-=1
               i += 1
            elif nums[i] != 0:
                i += 1
        return nums

print(Solution().moveZeroes([0,1,0,3,12]))

class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        i = 0

        for j in range(len(nums)):
            if nums[j] != 0:
                nums[i], nums[j] = nums[j],nums[i]
                i += 1

class Solution:
    def isValid(self, s: str) -> bool:
        #receive a string of parens
        #return boolean if matching, else False
        #ex: 

        stack = []

        parens = {
            '{':'}',
            '(':')',
            '[':']'
        }

        for paren in s:
            if paren in parens:
                stack.append(paren)
            else:
                if not stack:
                    return False
                else:
                    last = stack.pop()
                    if paren != parens[last]:
                        return False
        return not stack

    def logical_calc(array, op):
    #receive a list of the booleans
    #return  boolean back
    #ex: 
    
    #take the first two 
    #compare, then check against the 3rd one with the newest answer
    
    last_boolean = array[0]
    
    for i in range(1, len(array)):
        if op == 'AND':
            last_boolean = array[i] and last_boolean
        elif op == 'OR':
            last_boolean = array[i] or last_boolean
        else:
            last_boolean = array[i] ^ last_boolean
    
    return last_boolean

    def player_rank_up(pts):
     return False if pts < 100 else "Well done! You have advanced to the qualifying stage. Win 2 out of your next 3 games to rank up."
        
    
    class Solution:
    def decodeString(self, s: str) -> str:
        #receive a string of char and list 
        #return a string where 
        #ex:

        current_string = ''
        stack = []
        current_num = 0
        
        for item in s:
            if item.isdigit():
                current_num = current_num * 10 + int(item)
            elif item == '[':
                stack.append((current_string, current_num))
                current_num = 0
                current_string = ''
            elif item == ']':
                prev_string, repeat = stack.pop()
                current_string = prev_string + current_string * repeat
            else:
                current_string += item
        return current_string


                # class ListNode:
#     def __init__(self, val: int = 0, next: Optional['ListNode'] = None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        #receive the head of ll
        #return boolean if cycle , true, else False
        #ex: 

        if not head:
            return False
        
        slow = head
        fast = head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

            if slow == fast:
                return True
        return False

    class Solution:
    def decodeString(self, s: str) -> str:
        #receive a string of numbers next to chars
        #return a string where it's decoded
        #ex: 

        #if a number, add it to the stack as a number
        #if it is a [, add to the stack
        #if it is a ], pop off from stack

        stack = []
        current_string = ''
        current_num = 0

        for item in s:
            if item.isdigit():
                current_num = current_num * 10 + int(item)
            elif item == '[':
                stack.append((current_string, current_num))
                current_string = ''
                current_num = 0
            elif item == ']':
                prev, repeat = stack.pop()
                current_string = prev + repeat * current_string

            else:
                current_string += item
        return current_string
                
    class Solution:
    def longest_valid_parentheses(self, s: str) -> int:
        #receive a list of parens closing and opening
        #return length of longest paren seen
        #ex: '(()' => 2
        #.     i

        #iterate through the s
        #if it is an opening, add it to the stack
        #if closing, check if previous item on stack is opening


        stack = [-1]
        count = 0

        if not s:
            return count

        for i in range(len(s)):
            if s[i] == '(':
                stack.append(i)
            else:
                last = stack.pop()
                if not stack:
                    stack.append(i)
                else:
                    count = max(count, i - stack[-1])

        return count
                

                class Solution:
    def dailyTemperatures(self, temps: List[int]) -> List[int]:
        # receive a list of temps
        #return a list of ints that represents how much to wait for warmer days
        #ex: [65, 70, 72] => [1,1,1]

        #iterate through the temp
        #check if the current num is > greater than current stack
        #add in index
        #

        result = [0] * len(temps)
        stack = []

        for i in range(len(temps)):
            while stack and temps[i] > temps[stack[-1]]:
                idx = stack.pop()
                result[idx] = i - idx
            stack.append(i)
        return result

    # class ListNode:
#     def __init__(self, val: int = 0, next: Optional['ListNode'] = None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        #receive the head of linked list
        #return the nth node removed
        #ex: 

        #do a pass of count of how many nodes
        #then iterate through again to the count
        #then point it to the next next

        count = 0
        current = head

        while current:
            count +=1 
            current = current.next

        if n == count:
            return head.next

        current = head
        for i in range(count - n - 1):
            current = current.next
        current.next = current.next.next
        
        return head

    # class ListNode:
#     def __init__(self, val: int = 0, next: Optional['ListNode'] = None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        #receive the head
        #return the list where node is removed
        #ex: 

        #keep count
        #then iterate up to the node before count
        #move to the next node
        #move it to the next next node

        if not head:
            return 0

        count = 0
        current = head
        while current:
            count += 1
            current = current.next

        if n == count:
            return head.next

        curr = head

        for i in range(count - n - 1):
            curr = curr.next
        curr.next = curr.next.next
    
        return head

# class ListNode:
#     def __init__(self, val: int = 0, next: Optional['ListNode'] = None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        #receive a head of linked list
        #return the head of linked list where it's reversed
        #ex: 

        #iterate through with fast and slow
        #once fast reaches end
        #break the connection, reverse second half
        #then create a dummy node, add in from first list, then second list

        if not head or not head.next:
            return head

        slow = head
        fast = head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        second = slow.next
        slow.next = None

        cur = second
        prev = None

        while cur:
            next_node = cur.next
            cur.next = prev
            prev = cur
            cur = next_node

       
        first = head
        second = prev
        while second:
            first_next = first.next
            second_next = second.next
            first.next = second
            second.next = first_next
            first = first_next
            second = second.next

        return head

    class Solution:
    def minHarvestRate(self, apples: List[int], h: int) -> int:
        #receive the list of apples and an hour, he has to complete
        #return the min amt of hours needed to complete
        #ex: 

        left = 1
        right = max(apples)
        

        while left < right:
            mid = (left + right) // 2

            total_hours = 0

            for pile in apples:
                total_hours += math.ceil(pile/mid)

            if total_hours <= h:
                right = mid
            else:
                left = mid + 1
            

        return left

class Solution:
    def minHarvestRate(self, apples: List[int], h: int) -> int:
        #receive a list of apples
        #return the min amt of apple to finish in an hour
        #ex: 

        #while left < right
        #iterate through to track total amount of apples
        #if amt is less than h, then try to the left side if we can find min
        #else right = mid
        #return left


        left = 1
        right = max(apples)

        while left < right:
            mid = (left + right) // 2

            hours = 0
            for pile in apples:
                hours += math.ceil(pile / mid)

            if hours <= h: 
                right = mid
            else:
                left = mid + 1
        return left


class Solution:
    def search(self, nums: List[int], target: int) -> int:
        #receive a list of integers
        #return idx position where the target is found
        #ex: 

        #iterate on left and right
        #check if the mid is < target

        left = 0
        right = len(nums) - 1

        while left <= right:
            mid = (left + right) // 2

            if nums[mid] == target:
                return mid

            if nums[left] <= nums[mid]:
                if nums[left] <= target < nums[mid]:
                    right = mid - 1
                else:
                    left = mid + 1
            else:
                if nums[mid] < target <= nums[right]:
                    left = mid + 1
                else:
                    right = mid - 1
        return -1

class Solution:
    def search(self, nums: List[int], target: int) -> int:
        #receive a list of integers, and a target
        #return the idx position of the target
        #ex: 

        #keep left and right
        #while left < right
        #calc mid
        #check if nums. left and mid are sorted
        #then check if target lives in there
        #else check the other side
        #else return - 1


        left = 0
        right = len(nums) - 1


        while left <= right:
            mid = (left + right) // 2


            if nums[mid] == target:
                return mid

            if nums[left] <= nums[mid]:
                if nums[left] <= target < nums[mid]:
                    right = mid - 1
                else:
                    left = mid + 1
            else:
                if nums[mid] < target <= nums[right]:
                    left = mid + 1
                else:
                    right = mid - 1

        
        return -1

    class Solution:
    def kthSmallest(self, matrix: List[List[int]], k: int) -> int:
        #receive a list of m x n matrix
        #return kth number
        #ex: 

        #iterate through all of matrix

        result = []
        count = 0

        for row in range(len(matrix)):
            for col in range(len(matrix)):
                result.append(matrix[row][col])

        return sorted(result)[k-1]


from preloaded import *

health = 100
position = 0
coins = 0

def main():
    roll_dice()
    move()
    combat()
    get_coins()
    buy_health()
    print_status()

def any_arrows(arrows):
    #receive a list of objects of range and damaged
    #return boolean if any good arrows left
    #ex: 
    
    #iterate through the objects, check if damaged is == False
    #return True
    
    for arrow in arrows:
        if not arrow.get('damaged', False):
            return True
    return False

def has_unique_chars(string):
    #receive a case of letters
    #return boolean if unique chars
    #ex: 
    
    #put them into a set and check if it is unique
    
    
    return len(set(string)) == len(string)

def evil(n):
    #receive an integer
    #return string
    #ex: 
    
    #convert n to bin
    #count the 1's in it
    #based on 1's return specific string
    
    bin_num = bin(n)
    print(bin_num)
    
    count = 0
    
    for num in bin_num:
        print(num)
        if num == '1':
            count += 1
    print(count)
    return "It's Odious!" if count % 2 != 0 else "It's Evil!"

def digitize(n: int) -> list[int]:
    #receive integer
    #return a list of integer seeparated
    #ex: 423=> [4,2,3]
    
    #create a list
    #iterate through the integer in string
    #convert them back into num, push into list
    #andd add a ','
    
#     str_num = str(n)
#     result = []
#     for num in str_num:
#         result.append(int(num)) 
#     return result

    return [int(num) for num in str(n)]
    
    
    class Solution:
    def kthLargest(self, nums: List[int], k: int) -> int:
        #receive a list of integers
        #return the k int
        #ex:

        #create a heap of nums, of max heap
        #pop the top k
        #return the integer

        import heapq

        heapq.heapify(nums)

        for i in range(len(nums) - k):
            heapq.heappop(nums)
        returns num[0]

if not nums:
    return

heap = []
for num in nums:
    if ()


class Solution:
    def kthLargest(self, nums: List[int], k: int) -> int:
        #receive a list of integers
        #return the k int
        #ex:

        #create a heap of nums, of max heap
        #pop the top k
        #return the integer

        if not nums:
            return 

        heap = []

        for num in nums:
            if len(heap) < k:
                heapq.heappush(heap, num)
            elif num > heap[0]:
                heapq.heappop(heap)
        return heap[0]

def fillable(stock, merch, n):
    #receive a {}, '', int
    #return boolean => True if we have it in stock, else False
    #ex: stock = { 'socks': 3}, 'necklace' => False
    #ex: stock = { 'socks': 3}, 'socks', 4  => False
    #ex: stock = { 'socks': 3}, 'socks', 1  => True
    
    #iterate through stock
    #find the key that matches merch
    #check if n - key[value] > 0, return True, else return False
    
    for item in stock:
        print(item)
        if item == merch:
            if stock[item] - n < 0 :
                return False
            else:
                return True
        else:
            return False
        
    # Create a Python class that takes a name. 
# example usage: Python('Bubba')

class Python():
    def __init__(self, name):
        self.name = name

        def solve(strings : list[str]) -> list[int]:
    #receive a list of strings
    #return a list back of the correct amount of letters in the correct spot
    #ex: ['abhk']=> [2]
    
    #check if 'a' starts first
    #incrememnt the count
    #then add in the count into the list of result
    
    result = []
    
    for item in strings:
        count = 0
        for idx, char in enumerate(item.lower()):
            if ord(char) -97 == idx:
                count += 1
        result.append(count)
    return result
        

            def number_of_occurrences(element, sample):
    #receive a list of intergers
    #return an int of how many times it pops up
    #ex: [2,3,52,3] => 3 => 2
    
    return sample.count(element)

def solution(pairs):
    #receive an object of key-val pairs
    #return a string of the key-val
    
    #iterate through the key
    #take the key = val
    
    result = []
    
    for key, val in pairs.items():
        result.append(f'{key} = {val}')
        
    return ','.join(result)
        

        class Solution:
    def kthLargest(self, nums: List[int], k: int) -> int:
        #receive a function that takes an array of unsorted int
        #return kth largest int
        #ex: 

        #use a heap
        #add in numbers from nums
        #pop from heap until k

        import heapq

        result = []

        for num in nums:
            if len(result) < k:
                heapq.heappush(result, num)
            elif num > result[0]:
                heapq.heapreplace(result,num)
        return result[0]
        
class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        #receive origin points
        #return top 3 closest to 0,0

        #iterate through points
        #square them
        #add them to the heap
        #if greater than top 

        import heapq

        heap = []

        for i in range(len(points)):
            x,y = points[i]
            distance = x*x + y * y

            if len(heap) < k:
                heapq.heappush(heap, (-distance, i))
            elif distance < -heap[0][0]:
                heapq.heapreplace(heap, (-distance, i))
        return [points[idx] for val, idx in heap]

    import math

def movie(card, ticket, perc):
    #receive an int, int, and a percent
    #return the amount of times that B is cheap or close to A
    #ex: 
    
    #while the cost of B > A, keep adding up 
    
    count = 0
    
    cost_A = 0
    
    cost_B = card
    
    current_ticket = ticket * perc
    
    while cost_A <= math.ceil(cost_B):
        count += 1
        
        cost_B += current_ticket
        
        current_ticket *= perc
        
        cost_A = ticket * count
    return count


def sum_even_numbers(seq): 
    #receive a list of integers
    #return an integer of the total of even nums
    #ex: [3,2,1, 5, 6] => 2 + 6 = > 8 
    
    #iterate through list
    #check if num is even by mod 2, if no reminders, even
    
    return sum([num for num in seq if num % 2 == 0])


        class Solution:
    def kthLargest(self, nums: List[int], k: int) -> int:
        #receive a list of integer
        #return top k element
        #ex: 

        #iterate through the list of integers
        #place them in a heap
        #while the heap is < k, pop off
        #return top node from heap

        import heapq

        
        heap = []
        for num in nums:
            heapq.heappush(heap, num)
            if len(heap) > k:
                heapq.heappop(heap)
        return heap[0]

        class Solution:
    def kClosest(self, nums: List[int], k: int, target: int) -> List[int]:
        #receive a list of int, and a target
        #return a list of k elements closest to target
        #ex: [8,9]

        #itereate through the int
        #check the diff between target and int
        #if diff is close to 0, pop off into result

        import heapq

        heap = []

        for num in nums:
            item = (-abs(num - target), num)
            if len(heap) <k:
                heapq.heappush(heap, item)
            elif abs(num-target) < -heap[0][0]:
                heapq.heapreplace(heap, item)
        return sorted(num for _,num in heap)