"""
Create base Queue Tutorial notebook
FIFO (First-In-First-Out) data structure
"""

import sys
sys.path.append('.')
from tutorial_utils import create_base_notebook, save_notebook, create_markdown_cell

nb = create_base_notebook(
    title="บทเรียน: Queue (คิว)",
    description="""เรียนรู้เกี่ยวกับ Queue - โครงสร้างข้อมูลแบบ FIFO (First-In-First-Out)

## สิ่งที่จะได้เรียนรู้:
- **Level 1 (Basics)**: Queue Operations, `collections.deque`, Circular Queue
- **Level 2 (Intermediate)**: Time Complexity, Performance, Real-world Examples
- **Level 3 (Advanced)**: BFS, Priority Queue Introduction, Applications

## สาระสำคัญ:
- Queue คือโครงสร้างข้อมูลที่ทำงานแบบ FIFO (เข้าก่อน ออกก่อน)
- Operations หลัก: Enqueue, Dequeue, Front, Rear
- Python ใช้ `collections.deque` เป็น Queue ที่มีประสิทธิภาพ O(1)
- Applications: BFS, Task Scheduling, Print Queue, Message Queue

## เหมาะสำหรับ:
- ผู้ที่ต้องการเข้าใจ Queue และ FIFO principle
- ผู้ที่ต้องการเรียนรู้ BFS algorithm
- ผู้ที่เตรียมตัวสอบสัมภาษณ์งาน""",
    tutorial_type="queue"
)

toc_cell = create_markdown_cell("""## สารบัญ

### Part 0: Setup & Introduction
- 0.1 Introduction
- 0.2 What is Queue?
- 0.3 FIFO Principle
- 0.4 Queue vs Stack

### Part 1: Level 1 - Basics
- 1.1 Queue Operations (Enqueue, Dequeue, Front, Rear)
- 1.2 Implementation 1: collections.deque (Recommended)
- 1.3 Implementation 2: list (Why NOT recommended)
- 1.4 Implementation 3: Circular Queue
- 1.5 Comparison

### Part 2: Level 2 - Intermediate
- 2.1 Time Complexity Analysis
- 2.2 Performance Benchmarks
- 2.3 Internal Implementation
- 2.4 Real-world Examples
  - Task Scheduling
  - Print Queue
  - Message Queue
  - CPU Scheduling

### Part 3: Level 3 - Advanced
- 3.1 Breadth-First Search (BFS)
  - Graph Traversal
  - Tree Level-order Traversal
  - Shortest Path
- 3.2 Priority Queue Preview
- 3.3 Advanced Applications

### Part 4: Best Practices & Comparison
- 4.1 Queue vs Stack
- 4.2 When to Use Queue
- 4.3 Common Patterns

### Part 5: Summary & Exercises
- 5.1 Exercise Solutions
- 5.2 Summary
- 5.3 Resources

---
""")

nb['cells'].append(toc_cell)

output_file = "Queue_Tutorial.ipynb"
save_notebook(nb, output_file)

print(f"Created {output_file}")
print(f"Total cells: {len(nb['cells'])}")
print("\nNext steps:")
print("1. Run: python add_queue_basics.py")
print("2. Run: python add_queue_intermediate.py")
print("3. Run: python add_queue_advanced.py")
print("4. Run: python add_queue_final.py")
