"""
Chapter 6: 物件導向與魔法方法 (Dunder Methods)

在實作底層資料結構時，Python 是依靠第一章學過的「標籤」機制，搭配簡潔的 class 語法

==========

1. 類別的誕生：建構子 __init__ 與 self
在 C++ 中，我們有專門的 Constructor (建構子)，以及一個隱藏的 this 指標來代表當下的物件實體。
在 Python 中，對應的概念是 __init__ 魔法方法與 self 參數
- __init__：Python 的建構子 (Dunder)，它是 Python 系統保留的特殊方法，會在物件建立的瞬間自動被呼叫。
- self：對應 C++ 的 this 指標。在 Python 中，class 裡面的所有實體方法，第一個參數強制必須是 self。
它代表了「呼叫這個方法的物件本人」

程式碼範例：
class Student:
    # 建構子：當我們建立 Student 物件時，這段邏輯會自動執行
    def __init__(self, name, score):
        # 把外面傳進來的 name 和 score，綁定到「自己 (self)」身上
        self.name = name  
        self.score = score

    # 實體方法：第一個參數一樣必須是 self
    def show_info(self):
        print(f"Name: {self.name}, Score: {self.score}")

# 實例化物件：不需要寫 new，直接呼叫類別名稱即可
s1 = Student("Alice", 95)
s2 = Student("Bob", 80)

# 執行方法
s1.show_info()  # 輸出: Name: Alice, Score: 95

==========

2. 沒有指標，要怎麼寫 Linked List 的 Node ?
在 Python 中，因為本質上都是標籤（參考），我們根本不需要宣告指標符號
直接把另一個物件的標籤貼給 next 屬性就可以了。

程式碼範例：
# LeetCode 官方標準的 Node 定義
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next   # 用來貼另一個 Node 的標籤

# 1. 建立三個獨立的 Node
node1 = ListNode(1)
node2 = ListNode(2)
node3 = ListNode(3)

# 2. 把他們串起來 (建立單向鏈結)
# 將 node1 的 next 標籤，貼到 node2 物件上
node1.next = node2
node2.next = node3

# 3. 走訪一次 Linked List 給你看
curr = node1   # curr 是一個游標標籤，先貼在第一個節點上

while cur is not None:
    print(cur.val, end="->")
    cur = cur.next   # 把游標標籤撕下來，改貼到下一個節點上
print("None")
# 輸出: 1 -> 2 -> 3 -> None

在 Python 中，一律使用 . 來存取屬性，寫作 curr = curr.next

==========

3. 其他常見的魔法方法 (Dunder Methods)
在 C++ 中我們可能會去多載 (Overload) operator<< 讓 cout 可以直接印出物件。
在 Python 中，我們覆寫 __str__ 來達到相同的效果：
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    # 當這個物件被 print() 呼叫，或是被轉成字串 (str()) 時，會自動觸發這個方法
    def __str__(self):
        return f"座標位置: ({self.x}, {self.y})"

p = Point(3, 4)

# 系統底層偷偷呼叫了 p.__str__()
print(p)  
# 輸出: 座標位置: (3, 4)

"""
