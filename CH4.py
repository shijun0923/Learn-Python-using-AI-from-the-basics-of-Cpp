"""
Chapter 4: 控制流程的 Pythonic 寫法與 Comprehensions


在 Python 裡，迴圈的底層概念是迭代 (Iteration)
——也就是「直接把容器裡的東西一個一個拿出來看」，而不是去算它在哪個位置。

==========

1. 忘記 C 迴圈，擁抱 for ... in ...
在 Python 中，你不需要自己控制邊界條件，也不需要每次 i++ :

names = ["Alice", "Bob", "Charlie"]

# ❌ 帶有 C 語言殘影的寫法 (不 Pythonic)
for i in range(len(names)):
    print(names[i])

# ✅ 標準 Pythonic 寫法 (直接拿元素)
for name in names:
    print(name)

如果你真的需要用到索引，請使用 enumerate()。
=> for i, num in enumerate(nums):

==========

2. 雙指標的絕佳幫手：zip()
當你需要同時走訪兩個陣列(例如比對兩個字串，或是把兩個陣列的元素配對）
在 C 語言中你必須共用一個索引 i，但在 Python 中，zip() 是最優雅的解法
=> zip() 像是一條拉鍊，會把兩個以上的陣列，相同位置的元素打包成一對

程式碼範例：
prices = [100, 200, 300]
discounts = [10, 50, 0]

# 同時拿出對應位置的 price 與 discount
for price, discount in zip(prices,discounts):
    final_price = price-discount
    print(f"原價: {price}, 折扣: {discount}, 實付: {final_price}")

邊界防呆機制：
如果兩個陣列長度不一樣，zip() 會以「最短」的那個為準
多出來的部分會自動被捨棄，這點在處理不對稱資料時非常安全。

==========

3. 陣列生成式 (List Comprehension)：單行建構的藝術
它的作用是：將多行的 for 迴圈與 if 判斷，濃縮成一行程式碼，並直接產生一個新的陣列

語法公式：
[你要放入陣列的東西 for 變數 in 容器 if 條件判斷]

實戰比對 1：對陣列進行操作 (Map)
假設我們要將一個陣列裡的所有數字平方
nums = [1, 2, 3, 4, 5]

# ❌ 傳統寫法 (3 行，且每次 append 都有額外呼叫成本)
squares = []
for n in nums:
    squares.append(n * n)

# ✅ Comprehension 寫法 (1 行)
# 邏輯：把 n*n 放進陣列，條件是 n 從 nums 裡面來
squares = [n * n for n in nums]

實戰比對 2：過濾資料 (Filter)
假設我們只要挑出陣列中的偶數
nums = [1, 2, 3, 4, 5, 6]

# ❌ 傳統寫法 (4 行)
evens = []
for n in nums:
    if n % 2 == 0:
        evens.append(n)

# ✅ Comprehension 寫法 (1 行)
# 邏輯：把 n 放進陣列，條件是 n 從 nums 來，且 n % 2 == 0 必須成立
evens = [n for n in nums if n % 2 == 0]

- Comprehension 不只是「寫起來爽」
除了程式碼極度精簡，更重要的是效能
傳統的 for 迴圈加上 .append()，是在 Python 直譯器層級一次一次地呼叫函式
而 List Comprehension 是用 C 語言底層實作的迴圈機制，執行速度通常比傳統 for 迴圈快上 20% 到 50%

==========

4. 字典也能 Comprehension -> {key: value for 變數 in 容器}
names = ["Alice", "Bob", "Charlie"]

# 快速建立一個字典，key 是名字，value 是名字的長度
# 語法：{key: value for 變數 in 容器}
name_length_map = {name: len(name) for name in names}

print(name_length_map) 
# 輸出: {'Alice': 5, 'Bob': 3, 'Charlie': 7}

"""
