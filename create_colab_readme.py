"""
สร้าง README.md พร้อม links สำหรับเปิดใน Google Colab
"""

readme_content = """# 📚 Data Structure Tutorials (ภาษาไทย)

## บทเรียนครบชุดเกี่ยวกับ Linear Data Structures

### 🎯 เนื้อหาทั้งหมด:

1. **LinkedList Tutorial** (104 cells)
   - Singly & Doubly Linked Lists
   - collections.deque
   - Cycle Detection, LRU Cache
   - พร้อม PlantUML diagrams และ animations

2. **Stack Tutorial** (54 cells)
   - LIFO Operations
   - Expression Evaluation (Infix/Postfix)
   - DFS, Backtracking
   - N-Queens, Maze Solving

3. **Queue Tutorial** (39 cells)
   - FIFO Operations
   - Circular Queue
   - BFS, Level-order Traversal
   - Producer-Consumer Pattern

4. **PriorityQueue Tutorial** (66 cells)
   - Heap Internals
   - Top K, Merge K Lists
   - Dijkstra, Huffman Coding
   - **Process Scheduling Case Study** (Aging, MLFQ)

---

## 🚀 วิธีใช้งาน

### วิธีที่ 1: เปิดบน Local Machine

```bash
# 1. Clone repository
git clone https://github.com/YOUR_USERNAME/YOUR_REPO.git
cd YOUR_REPO

# 2. Install Jupyter
pip install jupyter notebook matplotlib pandas numpy

# 3. เปิด Jupyter
jupyter notebook
```

### วิธีที่ 2: เปิดบน Google Colab ⭐ (แนะนำ)

**Option A: ผ่าน GitHub (ถ้าอัพโหลด GitHub แล้ว)**

คลิก badges ด้านล่าง:

| Tutorial | Cells | Open in Colab |
|----------|-------|---------------|
| LinkedList | 104 | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/YOUR_USERNAME/YOUR_REPO/blob/main/linear%20data%20structure/LinkedList_Tutorial.ipynb) |
| Stack | 54 | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/YOUR_USERNAME/YOUR_REPO/blob/main/linear%20data%20structure/Stack_Tutorial.ipynb) |
| Queue | 39 | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/YOUR_USERNAME/YOUR_REPO/blob/main/linear%20data%20structure/Queue_Tutorial.ipynb) |
| PriorityQueue | 66 | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/YOUR_USERNAME/YOUR_REPO/blob/main/linear%20data%20structure/PriorityQueue_Tutorial.ipynb) |

**Option B: ผ่าน Google Drive**

1. อัพโหลดไฟล์ `.ipynb` ไปยัง Google Drive
2. คลิกขวา → "เปิดด้วย" → "Google Colaboratory"
3. เสร็จแล้ว! พร้อมใช้งาน

**Option C: อัพโหลดตรงใน Colab**

1. ไปที่ [Google Colab](https://colab.research.google.com)
2. File → Upload notebook
3. เลือกไฟล์ `.ipynb`

---

## 📖 โครงสร้างเนื้อหา

### 1. LinkedList Tutorial (104 cells)

**Part 0: Introduction**
- Linked List concepts
- Node structure

**Part 1: Basics**
- Singly Linked List
- collections.deque
- Doubly Linked List

**Part 2: Intermediate**
- Time Complexity
- Performance benchmarks
- Real-world examples

**Part 3: Advanced**
- Floyd's Cycle Detection
- LRU Cache
- Merge Sorted Lists

**Part 4: Best Practices**
- When to use
- Common patterns

**Part 5: Exercises** (พร้อมเฉลย)

---

### 2. Stack Tutorial (54 cells)

**Part 0: Introduction**
- LIFO concept
- Stack vs Queue

**Part 1: Basics**
- Push, Pop operations
- 3 implementations (deque, list, custom)

**Part 2: Intermediate**
- Time complexity
- Performance comparison

**Part 3: Applications**
- Expression Evaluation (Infix/Postfix)
- Bracket Matching
- DFS Traversal
- Backtracking (N-Queens, Maze)

**Part 4: Best Practices & Exercises**

---

### 3. Queue Tutorial (39 cells)

**Part 0: Introduction**
- FIFO concept
- Queue vs Stack

**Part 1: Basics**
- Enqueue, Dequeue
- deque vs list performance
- Circular Queue

**Part 2: Real-world Examples**
- Task Scheduler
- Print Queue
- Producer-Consumer

**Part 3: BFS Applications**
- Graph Traversal
- Tree Level-order

**Part 4: Best Practices**

**Part 5: Exercises** (พร้อมเฉลย)

---

### 4. PriorityQueue Tutorial (66 cells) ⭐ NEW!

**Part 0: Introduction**
- Why Priority Queue?
- Regular Queue vs Priority Queue

**Part 1: Basics**
- heapq module
- Min-heap & Max-heap

**Part 2: Heap Internals**
- **Heap Visualization** (Array + Tree)
- Manual Insert (Bubble-up)
- Manual Extract-Min (Bubble-down)
- Performance: Heap vs Sorted List

**Part 3: Advanced Applications**
- Median Finding (Two Heaps)
- Kth Largest in Stream
- Huffman Coding
- Dijkstra's Shortest Path

**Part 4: Process Scheduling Case Study** 🎯
- Basic Priority Scheduler
- **Aging Mechanism** (Prevent Starvation)
- **Multi-Level Feedback Queue (MLFQ)**
- Gantt Chart Visualization
- Real-world OS Scheduling

**Part 5: Best Practices**
- Common Patterns
- Performance Tips

**Part 6: Exercises** (พร้อมเฉลย)

---

## 🎓 Prerequisites

- Python 3.x
- Basic programming knowledge
- (Optional) ความรู้ Big O notation

## 📦 Required Libraries

```bash
pip install numpy matplotlib pandas
```

**หรือ ใน Colab (ติดตั้งอัตโนมัติ):**
```python
# ไม่ต้องติดตั้งอะไร! Colab มี libraries ครบแล้ว
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
import heapq
from collections import deque, Counter
```

---

## 🌟 Features

✅ **เนื้อหาภาษาไทย** - เข้าใจง่าย
✅ **Interactive Code** - รันและทดสอบได้ทันที
✅ **Visualizations** - กราฟ, ตาราง, animations
✅ **PlantUML Diagrams** - Flowcharts สำหรับ algorithms
✅ **Real-world Examples** - กรณีศึกษาจากระบบจริง
✅ **Exercises** - แบบฝึกหัดพร้อมเฉลย
✅ **263 Cells** - ครอบคลุมทุกหัวข้อ

---

## 📊 สถิติ

| Tutorial | Cells | Topics | Visualizations | Exercises |
|----------|-------|--------|----------------|-----------|
| LinkedList | 104 | 15 | 10+ | 5 |
| Stack | 54 | 12 | 8+ | 3 |
| Queue | 39 | 10 | 6+ | 3 |
| PriorityQueue | 66 | 16 | 12+ | 3 |
| **Total** | **263** | **53** | **36+** | **14** |

---

## 🤝 Contributing

หากพบข้อผิดพลาดหรือต้องการเพิ่มเนื้อหา:
1. Fork repository
2. สร้าง branch (`git checkout -b feature/AmazingFeature`)
3. Commit (`git commit -m 'Add AmazingFeature'`)
4. Push (`git push origin feature/AmazingFeature`)
5. เปิด Pull Request

---

## 📝 License

This project is licensed under the MIT License

---

## 📧 Contact

หากมีคำถามหรือข้อเสนอแนะ กรุณาติดต่อผ่าน Issues

---

## 🙏 Acknowledgments

- Python heapq documentation
- Introduction to Algorithms (CLRS)
- Real-world OS scheduling concepts

---

**สนุกกับการเรียนรู้ Data Structures! 🚀**

---

## 📅 Updates

- **2024-12**: สร้าง PriorityQueue Tutorial (66 cells)
  - เพิ่ม Process Scheduling Case Study
  - Aging, MLFQ schedulers
  - Heap visualizations

- **2024-12**: สร้าง Queue Tutorial (39 cells)
  - BFS applications
  - Circular Queue
  - Producer-Consumer

- **2024-12**: สร้าง Stack Tutorial (54 cells)
  - Expression evaluation
  - DFS, Backtracking

- **2024-12**: สร้าง LinkedList Tutorial (104 cells)
  - LRU Cache
  - Cycle detection
"""

# บันทึก README
with open('README.md', 'w', encoding='utf-8') as f:
    f.write(readme_content)

print("✓ สร้าง README.md สำเร็จ!")
print("\nไฟล์: README.md")
print("\nขั้นตอนถัดไป:")
print("1. แก้ไข YOUR_USERNAME และ YOUR_REPO ใน README.md")
print("2. อัพโหลดไปยัง GitHub:")
print("   git add README.md")
print("   git add \"linear data structure/*.ipynb\"")
print("   git commit -m \"Add tutorials and README\"")
print("   git push")
print("\n3. แล้ว Colab badges จะใช้งานได้!")
