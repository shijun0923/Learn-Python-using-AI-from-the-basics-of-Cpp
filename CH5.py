"""
Chapter 5: 函式的進階操作與參數傳遞


在 C 與 C++ 中，我們習慣精準控制參數是要「傳值 (Pass by Value)」還是「傳參考 (Pass by Reference)」
但在 Python 中，採用的是一種獨特的機制：Pass by Object Reference (傳物件參考)

理解這個機制，能幫助你在寫 DFS 或 Backtracking (回溯法) 時，
避免陣列狀態因為參數傳遞而發生預期外的污染或遺失

==========

1. 參數傳遞的真相：這取決於「物件是否可變」
當你把變數傳進函式時，Python 其實是把那個變數的「標籤」複製一份，貼到同一個物件上。
接下來會發生什麼事，完全取決於這個物件是 Immutable (不可變) 還是 Mutable (可變)

情況 A：傳遞 Immutable 物件 (整數、字串)
def modify_string(s):
    # s 原本貼在 "hello" 上，這行試圖改變它
    s = s + " world"
    print(f"函式內: {s}")  # 輸出: 函式內: hello world

my_text = "hello"
modify_string(my_text)
print(f"函式外: {my_text}")  # 輸出: 函式外: hello
-> 類似 pass by value

情況 B：傳遞 Mutable 物件 (List, Dictionary)
def modify_list(arr):
    # 直接修改陣列的內部結構
    arr.append(99)

my_nums = [1, 2, 3]
modify_list(my_nums)
print(f"函式外: {my_nums}")  # 輸出: [1, 2, 3, 99]
-> 類似 pass by reference

⚠️ LeetCode 致命陷阱：如果在函式內寫 arr = []，這樣做的風險是只會讓區域標籤 arr 改貼到一個全新的空陣列上
外部的陣列完全不會被清空。建議改成 arr.clear()，或是修改切片 arr[:] = []，才能真正進入原始記憶體將資料刪除

==========

2. 打包與解包機制：* 的魔法
在 C 語言中處理不定數量的參數極度麻煩（需要引入 stdarg.h 並使用巨集）
Python 利用 * (Asterisk) 提供了極其優雅的解法，這在矩陣操作中非常實用

解包 (Unpacking):
如果在 List 前面加上 *，就等於把 List 的中括號「拆掉」，把裡面的元素一個一個丟出來

實戰應用：二維矩陣轉置 (Transpose)

matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

# 結合上一章的 zip() 與解包魔法
# *matrix 會把三個橫列拆開丟給 zip，變成 zip([1,2,3], [4,5,6], [7,8,9])
transposed = list(zip(*matrix))

print(transposed)  # 輸出: [(1, 4, 7), (2, 5, 8), (3, 6, 9)]

==========

3. 匿名函式 (Lambda) 與自定義排序
在 C++ 中，如果我們想改變 std::sort 的排序規則（例如針對 struct 的特定欄位排序）
我們必須在外面額外寫一個 bool cmp(...) 的比較函式。
Python 允許你利用 lambda (匿名函式) 隨寫隨用，這是 Greedy (貪婪演算法) 題型中最核心的起手式

語法公式： lambda 輸入參數: 回傳結果

實戰應用：區間排序 (Interval Scheduling)
假設我們有一個二維陣列，代表多個活動的 [開始時間, 結束時間]。我們需要依照「結束時間」來由小到大排序

intervals = [[1, 3], [8, 10], [2, 6], [15, 18]]

# Python 的 sort() 預設會比較第一個元素，如果第一個一樣才比第二個。
# 透過 key 參數，我們可以告訴它「請拿陣列的 index 1 (結束時間) 來當作排序基準」
intervals.sort(key=lambda x: x[1])

print(intervals)
# 輸出: [[1, 3], [2, 6], [8, 10], [15, 18]]

邏輯走訪：
當 sort() 準備比較元素時，它會把裡面的小陣列（例如 [1, 3]）當作參數傳給 x
然後 lambda 函式會回傳 x[1] (也就是 3) sort() 接著就會用這些回傳的結束時間來決定整體的排列順序

==========

4. map()：無差別的全體映射
map 的核心概念是：對陣列裡的每一個元素，都套用你指定的函式，然後收集結果
語法：map(規則函式, 你的陣列)

程式碼範例：
nums = [1, 2, 3, 4, 5]

# 我們把 "把數字平方" 的規則 (lambda x: x * x) 傳給 map
squared_iterator = map(lambda x: x * x, nums)

# 陷阱：在 Python 3 中，map 回傳的不是 List，而是一個「迭代器 (Iterator)」
print(squared_iterator)  
# 輸出: <map object at 0x...> (這只是告訴你準備好運算了，但還沒實際動手)

# 必須用 list() 強制解包，它才會真正去執行運算
squared_nums = list(squared_iterator)
print(squared_nums)  
# 輸出: [1, 4, 9, 16, 25]

==========

5. filter()：嚴格的邏輯守衛者
filter 的核心概念是：對陣列裡的每一個元素套用規則，只有當規則回傳 True 時，這個元素才會被保留下來
語法：filter(判斷函式, 你的陣列)

程式碼範例：
nums = [1, 2, 3, 4, 5, 6]

# 我們把 "判斷是否為偶數" 的規則 (lambda x: x % 2 == 0) 傳給 filter
evens_iterator = filter(lambda x: x % 2 == 0, nums)

# 一樣會回傳迭代器，必須用 list() 解包
evens = list(evens_iterator)
print(evens)  
# 輸出: [2, 4, 6]

"""
