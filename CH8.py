"""
Chapter 8: 標準函式庫 (collections & heapq)

在 C++ 中，我們有 STL (Standard Template Library) 提供了 std::queue、std::priority_queue 等強大的工具。
在 Python 中，對應的武器庫就是內建的 collections 與 heapq 模組。
這兩個模組是你在 LeetCode 實戰中最常 import 的救命仙丹。掌握它們，能讓你避開許多底層實作的坑，專注在演算法邏輯上

==========

1. collections.deque：雙向佇列 (BFS 與 Sliding Window 必備)
在 Python 中，雖然 List 可以用 append() 加資料，用 pop() 拿資料，把它當作堆疊 (Stack) 來用效能很好
但如果你把它當作佇列 (Queue) 來用，也就是執行 list.pop(0) 來拿出最前面的元素，這是一場災難
因為 List 的底層是連續記憶體，當你拔掉第 0 個元素時，後面的所有元素都要往前挪一格，時間複雜度高達 O(N)
deque (Double-Ended Queue) 的底層實作了雙向鏈結串列 (Doubly Linked List)
它的核心價值在於：無論是從頭部還是尾部新增或刪除資料，時間複雜度永遠是 O(1)

程式碼範例：
from collections import deque

# 建立 deque
queue = deque([1, 2, 3])

# 從右邊加入 (等同於 queue)
queue.append(4)
print(queue)  # 輸出: deque([1, 2, 3, 4])

# 從左邊加入
queue.appendleft(0)
print(queue)  # 輸出: deque([0, 1, 2, 3, 4])

# 從左邊拿出 (O(1) 效能，這是 BFS 走訪 Tree 必備操作)
first_item = queue.popleft()
print(first_item)  # 輸出: 0
print(queue)       # 輸出: deque([1, 2, 3, 4])

==========

2. collections.Counter：頻率計數神器
在解字串異位詞 (Anagram) 或是尋找陣列中出現最多次的元素時，我們通常會建立一個 Dictionary 來記錄每個元素出現的次數
Counter 是 Dictionary 的強化版，它自動幫你處理了「如果 Key 不存在，就預設為 0」的邏輯，並內建了許多強大的統計功能

程式碼範例：
from collections import Counter

nums = [1, 1, 1, 2, 2, 3]

# 瞬間完成頻率統計
freq = Counter(nums)
print(freq)  
# 輸出: Counter({1: 3, 2: 2, 3: 1})

# 查詢某個數字出現的次數 (就算是不存在的數字，也不會報錯，直接回傳 0)
print(freq[1])   # 輸出: 3
print(freq[99])  # 輸出: 0

# LeetCode 殺手鐧：直接抓出出現次數前 K 名的元素
# 例如抓出出現次數最多的前 2 名
top_two = freq.most_common(2)
print(top_two)  
# 輸出: [(1, 3), (2, 2)]  (回傳的是一個裝著 Tuple 的 List)

==========

3. heapq：優先佇列 (Priority Queue / Greedy 必備)
在 C++ 中，std::priority_queue 預設是 Max-Heap (大頂堆，最大的數字在最前面)
但在 Python 中，heapq 模組永遠只實作 Min-Heap (小頂堆，最小的數字在最前面)
# min_heap 的樹 -> 完全二元樹、父節點的值小於或等於子節點的值

程式碼範例：
import heapq

# 準備一個普通的 List
min_heap = []

# 把數字推進 Heap 中 (時間複雜度 O(log N))
heapq.heappush(min_heap, 10)
heapq.heappush(min_heap, 2)
heapq.heappush(min_heap, 5)

# 印出底層陣列，你會發現最小的 2 自動浮到了 index 0 的位置
print(min_heap)  # 輸出: [2, 10, 5]

# 把最小的數字彈出來 (時間複雜度 O(log N))
smallest = heapq.heappop(min_heap)
print(smallest)  # 輸出: 2
print(min_heap)  # 輸出: [5, 10]

==========

怎麼在 Python 實作 Max-Heap ?
既然 Python 只有 Min-Heap，當你需要 Max-Heap 的時候，標準的駭客解法是：把數字乘上 -1 再丟進去

import heapq

# 準備一個普通的陣列
max_heap = []

# 我們有一組原始數字：10, 20, 5
# 放入時，統一乘上 -1
heapq.heappush(max_heap, -10)
heapq.heappush(max_heap, -20)
heapq.heappush(max_heap, -5)

# 我們印出底層陣列來看看
print(max_heap)
# 輸出: [-20, -10, -5]

如何正確地把數字取出來？
當你需要拿出最大值時，只要把它彈出來，並記得再乘一次 -1 把它還原即可

# heappop 會確保彈出 Heap 裡面「最小的數字」(也就是 -20)
# 我們在外面立刻補上 * -1，將它還原回真實世界的值
largest = heapq.heappop(max_heap) * -1

print(f"取出的最大值: {largest}")
# 輸出: 取出的最大值: 20

# 看看剩下的 Heap 長怎樣
print(max_heap)
# 輸出: [-10, -5] 
# (此時 -10 自動浮上來成為新的 Root，完美對應原本第二大的數字 10)

"""
