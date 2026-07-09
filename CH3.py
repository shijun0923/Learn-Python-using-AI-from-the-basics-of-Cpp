"""
Chapter 3: 雜湊結構 (Dictionary 與 Set)


在 C++ 中，為了解決陣列搜尋過慢的問題，我們會從 std::vector 轉向使用 std::unordered_map 與 std::unordered_set
在 Python 中，對應的型態就是 dict (字典) 與 set (集合)
它們的底層核心都是 Hash Table (雜湊表)
-> two pointers, sliding window

==========

1. Hash Table 的底層邏輯 - 空間換取時間
當你把一個鍵值 (Key) 放進去時，底層會透過一個 Hash Function 計算出一串數字
直接對應到記憶體陣列的 index
- 極致的效率：無論裡面存了 10 個還是 100 萬個元素，新增、刪除、查詢的攤提時間複雜度都是 O(1)
- 關鍵限制：作為 Key 的物件必須是 Immutable (不可變的)。你可以用整數、字串、Tuple 當 Key，
           但絕對不能用 List，因為 List 內容會變，Hash 值就無法固定。

==========

2. Dictionary (字典)：鍵值對的主要選擇
dict 是由 Key-Value Pair 組成的結構。在實作 Sliding Window (滑動視窗) 題型時，
我們極度頻繁地使用 dict 來記錄視窗內各個字元或數字出現的頻率。

程式碼範例：
# 建立一個空字典
freq_map = {}

# 新增與修改 (O(1))
freq_map['A'] = 1
freq_map['B'] = 2
freq_map['A'] += 1  # 修改已有 Key 的 Value

print(f"目前字典: {freq_map}")  # {'A': 2, 'B': 2}

# 查詢與防呆機制
# 如果直接寫 freq_map['C'] 會報錯 (KeyError)
# LeetCode 常用安全寫法：.get(key, default_value)
count_C = freq_map.get('C', 0)   # 這個 0 是預設值 (Default Value)，也就是一個安全防呆機制：
                                  「如果在字典裡找不到 'C' 這個標籤，就回傳 0 給我」
print(f"C 的數量: {count_C}")

==========

3. Set (集合)：去重的過濾器
set 就像是「只有 Key，沒有 Value」的字典。它的最大用途是快速去重與快速判斷元素是否存在
=> 處理 Graph 和確認 Two Pointers 的邊界條件時，常用來記錄已經走訪過的節點

程式碼範例：
nums = [1, 2, 2, 3, 3, 3]

# 1. 陣列快速去重複
unique_nums = set(nums)
print(f"去重後: {unique_nums}")  # {1, 2, 3}

# 2. 判斷是否存在 (O(1))
# 如果用 nums 陣列查 3 是否在裡面，最糟要 O(N)
# 用 set 查，只要 O(1)
if 3 in unique_nums:
    print("3 在集合中")
    
# 3. 新增與移除
unique_nums.add(4)
unique_nums.remove(1)

==========

實戰應用：避開 O(N^2) 的效能災難
leetcode 1. Two sums

def two_sum(nums, target):
    # key 存數字，value 存 index
    seen = {}  
    for i, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            # 找到配對，回傳兩個 index
            return [seen[complement], i]
        # 沒找到，把自己加入字典
        seen[num] = i
    return []
=> O(N)

# 核心語法解析：enumerate
在 C 語言中，如果你要同時知道陣列的 index 和數值，你會寫：
for (int i = 0; i < len; i++) { int num = nums[i]; }
在 Python 中，enumerate(nums) 是一個語法糖，它會同時把 index 丟給 i，把數值丟給 num
這讓程式碼更簡潔，也是標準的 Pythonic 寫法。

"""
