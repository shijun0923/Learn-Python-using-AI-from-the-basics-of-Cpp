"""
Chapter 1: 變數即標籤 (Everything is an Object) 與基礎 I/O


1. 記憶體模型的顛覆：從「箱子」到「標籤」
在 C/C++ 中，宣告變數像是「準備一個固定大小的箱子，把數值放進去」。
例如 int a = 10; 會在記憶體配置 4 bytes。當你執行 $a = 20;$ 時
底層行為是將這 4 bytes 空間裡的內容覆寫，變數的記憶體位址不變。

在 Python 中，變數只是貼在物件上的「標籤」。
數值本身是一個獨立的物件 (Object)，動態分配在記憶體中。這代表 Python 沒有固定大小的 int
整數可以無限大，這點在實作 Bit Manipulation（位元運算）時會產生與 C 語言完全不同的行為。

程式碼邏輯走訪：

# 1. 建立物件 10，並貼上標籤 a
a = 10
print(f"a 的值: {a}, 記憶體位址 (id): {id(a)}")

# 2. 建立物件 20，將標籤 a 撕下，改貼到 20 上 => 不是把原本的記憶體空間覆寫!
a = 20
print(f"a 的值: {a}, 記憶體位址 (id): {id(a)}")

# 3. 建立標籤 b，貼到已存在的物件 20 上 => id(a) == id(b) 會成立
b = 20
print(f"b 的值: {b}, 記憶體位址 (id): {id(b)}")

==========

2. 輸入與輸出：取代 printf 與 scanf，以及 LeetCode 效能優化
Python 取消了格式控制符（如 %d, %s），並引進了更安全的字串格式化方式。
同時，在刷 LeetCode 處理海量輸入時，原生的輸入函式會有致命的效能瓶頸。

實作範例：

import sys

# input() 預設讀取一行字串，如果是數字必須手動轉型
age_str = input("請輸入你的年齡: ")
age = int(age_str)

# f-string：字串前加上 f，直接將變數放入 {} 中
print(f"明年你會是 {age + 1} 歲。")

# 【LeetCode 效能優化 I/O】
# 在 LeetCode 遇到百萬級別測資時，使用 input() 的風險是導致 TLE (Time Limit Exceeded)。
# 建議改成使用 sys.stdin.readline。
def fast_io_example():
    # .readline() 讀取一整行，速度遠快於 input()
    # .strip() 用來去除字串頭尾的空白符號與換行符號 (\n)
    fast_input = sys.stdin.readline().strip()
    print(f"快速讀取的資料: {fast_input}")

==========

總結：
- 變數是標籤：理解這一點，後續實作節點 (Node) 互相連接時，才不會搞錯指標邏輯
- 字串處理：善用 f-string
- I/O 優化

"""
