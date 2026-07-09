"""
Chapter 2: 內建強大容器 (List, Tuple, String) 與 Slice 操作


1. Python List：裝滿「標籤」的動態陣列
在 Python，list 的底層是一個裝滿「指標(標籤)」的連續記憶體陣列。
這塊陣列裡的每一個元素（通常是 8 bytes），都指向記憶體中某個實際的物件。
這也是為什麼 Python 的 list 可以同時混裝整數、字串甚至是另一個 list，因為它存的只是參考位址

它與 std::vector 一樣，具備動態擴容（Dynamic Resizing）的特性：
當陣列容量滿了，系統會自動申請一塊更大的連續記憶體（通常是原本的 1.125 倍到 2 倍）
把舊的指標搬過去，再釋放舊陣列

複雜度備忘錄：
append(val)：加在尾端，攤提時間複雜度為 O(1)
pop()：移除並回傳尾端元素，時間複雜度為 O(1)
insert(index, val)：插在中間，因為要把後面的指標全部往後挪，時間複雜度為 O(N)

# 初始狀態
nums = [10, 20, 30]
print(f"初始陣列: {nums}")

程式碼範例：
# 1. append(val) - 新增元素到尾端
nums.append(40)
print(f"執行 append(40) 後: {nums}")                        # [10,20,30,40]

# 2. pop() - 移除並回傳元素 (預設為尾端)
last_item = nums.pop()
print(f"執行 pop() 後: {nums}, 取出的元素為: {last_item}")   # [10,20,30]

# 3. insert(index, val) - 在指定索引位置插入元素
nums.insert(1, 15)
print(f"執行 insert(1, 15) 後: {nums}")                     # [10,15,20,30]

==========

2. String 的致命陷阱：不可變性 (Immutability)
這是 C++ 轉 Python 時最容易踩到的效能與語法地雷。
在 C++ 中，std::string 是 Mutable (可變的)，你可以直接寫 s[0] = 'a';
但在 Python 中，字串是 Immutable (不可變的)。一旦創造出來，裡面的內容永遠無法被修改。

錯誤示範：
s = "hello"
# 下面這行會直接報錯：TypeError: 'str' object does not support item assignment
s[0] = "H"

正確的字串修改寫法：
如果題目要求反轉或頻繁修改字串，必須先將字串打散成裝滿單一字元的 list
在 list 上修改（時間複雜度 O(1)），最後再用 ''.join() 縫合：
s = "hello"
# 1. 轉成 List (Mutable)
char_list = list(s)  # ['h', 'e', 'l', 'l', 'o']

# 2. 修改內容
char_list[0] = "H"   # ['H', 'e', 'l', 'l', 'o']

# 3. 縫合回去 (這是一個 O(N) 的高效操作)
# '' 代表用「空字串」當作黏著劑
new_s = "".join(char_list)  # "Hello"
# 如果寫 new_s = "-".join(char_list) => "H-e-l-l-o"

==========

3. Tuple (元組)
你可以把 Tuple 想像成「唯讀的 List」，或是 C 語言中用來打包多個型態不同變數的「輕量級 struct」

- 基礎語法與不可變性 (Immutability)
Tuple 使用小括號 () 來建立（相較於 List 的中括號 []）。它與字串一樣是 Immutable (不可變的)

# 建立 Tuple
point = (10, 20)

# 讀取資料 (與 List 一樣，時間複雜度 O(1))
print(point[0])  # 輸出: 10

# 試圖修改資料 (會引發 TypeError)
# point[0] = 99  # 這樣寫會直接報錯，因為 Tuple 一旦建立就無法修改

語法陷阱：如果你要建立只有一個元素的 Tuple，寫 t = (1) 的風險是 Python 會把它當作單純的數學運算括號，變成整數 1
建議改成 t = (1,)，加上一個逗號，明確告訴系統這是一個 Tuple

- 多變數賦值 (Tuple Unpacking)
我們在之前學過 enumerate() 和 zip()，其實它們底層回傳的都是 Tuple。
Python 允許你直接把 Tuple 裡面的值「拆解」給多個變數，這叫作 Unpacking

# 基礎拆解
coordinate = (5, 15)
x, y = coordinate
print(f"x={x}, y={y}")  # 輸出: x=5, y=15

# 經典的 Pythonic 變數交換 (完全不需要 temp 變數)
a = 1
b = 2

# 右邊先打包成 (2, 1) 的 Tuple，左邊再拆解給 a 和 b
a, b = b, a   # 創造 Tuple 的靈魂是「逗號」=> 只要有逗號把數值隔開，直譯器就會自動把它們打包成 Tuple
print(f"a={a}, b={b}")  # 輸出: a=2, b=1

- LeetCode 實戰殺手鐧：Hashability (可雜湊性)
只有 Immutable (不可變) 的物件，才能成為 Dictionary 的 Key 或放進 Set 中

如果今天你在解一題二維網格 (Grid) 的 BFS 或 DFS 題目，你需要記錄哪些座標已經走訪過
✅ 標準寫法 (使用 Tuple)：
使用 (row, col)。因為 Tuple 不可變，Hash 值永遠固定，可以完美放入 Set 達到 O(1) 的查詢效能

BFS 狀態記錄邏輯：
visited = set()  # 建立用來記錄走訪狀態的 Set

# 假設我們現在走到座標 (2, 3)
r = 2
c = 3

# 將座標打包成 Tuple 加入 Set
visited.add((r, c))

# 下一次準備走訪前，用 Tuple 檢查是否走過 (時間複雜度 O(1))
if (r, c) in visited:
    print("這個座標已經走過了")

==========

4. 語法糖切片 (Slicing)：一行抵一個迴圈
Python 提供了一種極度強大的陣列與字串截取語法：[start:stop:step]
- start: 起始索引（包含)
- stop: 結束索引（不包含）
- step: 步伐（預設為 1，可以是負數）

程式碼範例：
nums = [0, 1, 2, 3, 4, 5]
print(nums[1:4])     # [1, 2, 3] (取 index 1 到 3)
print(nums[:3])      # [0, 1, 2] (不寫代表從頭開始)
print(nums[3:])      # [3, 4, 5] (不寫代表直到尾端)
print(nums[::2])     # [0, 2, 4] (每跳 2 步取一個)

# LeetCode 最常用：字串/陣列翻轉
# 步伐為 -1 代表從尾巴往回走
s = "abcde"
print(s[::-1])       # "edcba"

切片的記憶體代價（重要）：
在原生的 Python list 中，切片操作會產生一個全新的 list 物件 (Shallow Copy)
因此，在寫遞迴（例如 Binary Search 或 Merge Sort）時
絕對不要把切片後的陣列當成參數往下傳，這會導致記憶體爆掉 (Memory Limit Exceeded)。
正確做法是像 C 語言一樣，傳入原始陣列，並加上 left 與 right 的 index 參數來控制範圍。

"""
