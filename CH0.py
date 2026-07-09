"""
> 基礎轉換篇：忘記 C 的記憶體模型

Chapter 1: 變數即標籤 (Everything is an Object) 與基礎 I/O
- 打破 C 語言「變數是裝著數值的箱子」的觀念。在 Python 中，變數只是貼在物件上的「標籤」。
- 基礎的輸入輸出與字串格式化 (f-string，完全取代 %d 與 %s)。
- 動態型別 (Dynamic Typing) 的運作原理。

Chapter 2: 內建強大容器 (List, Tuple, String) 與 Slice 操作
- 對應 C++ 的 std::vector 與 std::string。
- 探討 Python 中 Mutable (可變) 與 Immutable (不可變) 的致命差異。
- 切片機制 (Slicing)：如何用一行程式碼完成字串反轉或陣列分割。

Chapter 3: 雜湊結構 (Dictionary 與 Set)
- 對應 C++ 的 std::unordered_map 與 std::unordered_set。
- Python 字典底層的 Hash Table 概念，以及為何它們在解 Two Pointers 或 Sliding Window 題型時效率極高。


> 語法進階篇：寫出 Pythonic 的程式碼

Chapter 4: 控制流程的 Pythonic 寫法與 Comprehensions
- 放棄 for(int i=0; i<n; i++)，改用 for ... in ...、enumerate() 與 zip()。
- List Comprehension (串列生成式)：將多行 for 迴圈與 if 判斷濃縮成單行的高效寫法。

Chapter 5: 函式的進階操作與參數傳遞
- Python 沒有 C 語言的 Pass by Value 或 Pass by Pointer，只有 Pass by Object Reference。
- 解開 *args 與 kwargs 的打包與解包機制。
- Lambda 函式與常用高階函式 (map, filter)。
- 物件導向與底層篇：架構與資源管理

Chapter 6: 物件導向與魔法方法 (Dunder Methods)
- class 的建立，以及與 C++ struct / class 的差異。
- 沒有指標要怎麼刻出 Linked List 或 Binary Tree 的 Node？
- __init__ 建構子與 self 參數的意義。

Chapter 7: 記憶體管理與 GC 機制 (Garbage Collection)
- 不需要再手動 new 與 delete。
- 探討 Python 的 Reference Counting (參考計數) 與 Mark-and-Sweep，理解變數何時會被系統自動回收。

Chapter 8: 演算法與資料結構的標準函式庫 (collections & heapq)
- 實戰應用：collections.deque (雙向佇列，效能遠勝原生 List)、collections.Counter。
- 實戰應用：heapq (對應 C++ 的 std::priority_queue，Greedy 演算法必備)。
- Bitwise 操作在 Python 中的特殊現象（整數無上限長度造成的負數二進位問題）。
"""
