"""
Add LinkedList Final (Part 4-5: Best Practices, Summary, Exercises)
"""
import json

with open('LinkedList_Tutorial.ipynb', 'r', encoding='utf-8') as f:
    nb = json.load(f)

new_cells = [
    {"cell_type": "markdown", "metadata": {}, "source": ["---\n# Part 4: COMPARISON & BEST PRACTICES"]},
    {"cell_type": "markdown", "metadata": {}, "source": ["## 4.1 Decision Tree: เลือก Data Structure ไหนดี?\n\n```\nต้องการ random access บ่อย?\n├─ YES → Array (list)\n└─ NO → ต้องการ insert/delete ที่หัว/ท้าย บ่อย?\n    ├─ YES → deque หรือ Doubly Linked List\n    └─ NO → Custom requirements?\n        ├─ YES → Custom Linked List\n        └─ NO → ใช้ list (ง่ายที่สุด)\n```\n\n### แนวทางเลือก:\n\n| Requirement | Recommendation |\n|-------------|----------------|\n| Stack/Queue | `collections.deque` |\n| Random access | `list` |\n| Insert at both ends | `deque` |\n| LRU Cache | Custom DLL + HashMap |\n| General purpose | `list` (default) |"]},
    {"cell_type": "markdown", "metadata": {}, "source": ["## 4.2 Best Practices\n\n### ✅ DO:\n1. **ใช้ deque สำหรับ Stack/Queue**\n   ```python\n   from collections import deque\n   stack = deque()\n   queue = deque()\n   ```\n\n2. **ใช้ list เมื่อต้องการ random access**\n   ```python\n   data = [1, 2, 3, 4, 5]\n   print(data[2])  # O(1)\n   ```\n\n3. **เก็บ tail pointer ใน custom LL**\n   ```python\n   class LinkedList:\n       def __init__(self):\n           self.head = None\n           self.tail = None  # O(1) append\n   ```\n\n### ❌ DON'T:\n1. **อย่าใช้ list เป็น Queue**\n   ```python\n   # Bad: O(n)\n   queue = []\n   queue.pop(0)  # Slow!\n   \n   # Good: O(1)\n   from collections import deque\n   queue = deque()\n   queue.popleft()  # Fast!\n   ```\n\n2. **อย่า implement linked list เมื่อไม่จำเป็น**\n   - ใช้ built-in collections ก่อน\n   - Custom implementation เมื่อมี specific requirements"]},
    {"cell_type": "markdown", "metadata": {}, "source": ["---\n# Part 5: SUMMARY & EXERCISES"]},
    {"cell_type": "markdown", "metadata": {}, "source": ["## 5.1 สรุป Linked List Tutorial\n\n### สิ่งที่เรียนรู้:\n\n**Level 1 - Basics:**\n- ✅ Node และ Link concept\n- ✅ Singly/Doubly Linked List\n- ✅ collections.deque\n\n**Level 2 - Intermediate:**\n- ✅ Time Complexity Analysis\n- ✅ Internal Implementation\n- ✅ Performance Benchmarks\n- ✅ Real-world Examples\n\n**Level 3 - Advanced:**\n- ✅ Reverse, Cycle Detection\n- ✅ Merge Sorted Lists\n- ✅ LRU Cache\n\n### Time Complexity Cheat Sheet:\n\n| Operation | Array | Singly LL | Doubly LL | deque |\n|-----------|-------|-----------|-----------|-------|\n| Access | O(1) | O(n) | O(n) | O(n) |\n| Search | O(n) | O(n) | O(n) | O(n) |\n| Insert head | O(n) | O(1) | O(1) | O(1) |\n| Insert tail | O(1)* | O(n) | O(1) | O(1) |\n| Delete | O(n) | O(n) | O(1)** | O(1)*** |\n\n*O(1) amortized  \n**With reference to node  \n***At ends only\n\n### เมื่อไหร่ใช้อะไร:\n\n✅ **Use list**: Random access, default choice  \n✅ **Use deque**: Stack, Queue, insert/delete at ends  \n✅ **Use custom LL**: Special requirements, interview prep"]},
    {"cell_type": "markdown", "metadata": {}, "source": ["## 5.2 Exercises\n\n### Exercise 1: Find Middle Element\nเขียนฟังก์ชันหา middle element ของ linked list ใน O(n) time, O(1) space\n\n### Exercise 2: Remove Duplicates\nเขียนฟังก์ชันลบ nodes ที่ซ้ำกันออกจาก sorted linked list\n\n### Exercise 3: Palindrome Check\nตรวจสอบว่า linked list เป็น palindrome หรือไม่\n\n### Exercise 4: Rotate List\nหมุน linked list ไปทางขวา k ตำแหน่ง"]},
    {"cell_type": "markdown", "metadata": {}, "source": ["## 5.3 Additional Resources\n\n### แหล่งเรียนรู้เพิ่มเติม:\n- [LeetCode Linked List Problems](https://leetcode.com/tag/linked-list/)\n- [Python collections.deque](https://docs.python.org/3/library/collections.html#collections.deque)\n- [Real Python - Linked Lists](https://realpython.com/linked-lists-python/)\n- [GeeksforGeeks - Linked List](https://www.geeksforgeeks.org/data-structures/linked-list/)\n\n### ขั้นตอนต่อไป:\n1. ✅ LinkedList Tutorial สำเร็จ!\n2. ➡️ ต่อไป: **Stack Tutorial** - เรียนรู้ LIFO และ applications (DFS, Expression Evaluation)\n3. ➡️ หลังจากนั้น: **Queue Tutorial** - FIFO และ BFS\n4. ➡️ สุดท้าย: **Priority Queue Tutorial** - Heap และ Dijkstra's Algorithm\n\n---\n\n## 🎉 ยินดีด้วย! คุณจบ Linked List Tutorial แล้ว\n\n**สิ่งที่คุณสามารถทำได้ตอนนี้:**\n- ✅ เข้าใจ Linked List และ deque\n- ✅ เลือก data structure ที่เหมาะสม\n- ✅ Implement advanced algorithms\n- ✅ พร้อมสำหรับ Stack & Queue!\n\n**Happy Coding! 🚀**"]}
]

nb['cells'].extend(new_cells)

with open('LinkedList_Tutorial.ipynb', 'w', encoding='utf-8') as f:
    json.dump(nb, f, ensure_ascii=False, indent=1)

print(f"Added {len(new_cells)} cells")
print(f"Total cells: {len(nb['cells'])}")
print("\n🎉 LinkedList Tutorial COMPLETE!")
print(f"   Total: {len(nb['cells'])} cells")
print("\nNext: Create Stack Tutorial")
