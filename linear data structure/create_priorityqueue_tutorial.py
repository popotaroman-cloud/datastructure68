"""Create PriorityQueue Tutorial - Focus on heapq"""
import sys
sys.path.append('.')
from tutorial_utils import create_base_notebook, save_notebook, create_markdown_cell

nb = create_base_notebook(
    title="บทเรียน: Priority Queue & Heap",
    description="""เรียนรู้เกี่ยวกับ Priority Queue และ Heap

## สิ่งที่จะได้เรียนรู้:
- **Level 1**: Priority Queue concept, heapq library
- **Level 2**: Heap internals, Time Complexity
- **Level 3**: Applications (Top K, Merge K lists, Dijkstra preview)

## สาระสำคัญ:
- Priority Queue = Queue ที่มี priority (สำคัญกว่าออกก่อน)
- Python ใช้ **heapq** module (min-heap)
- Heap = Complete Binary Tree ที่เก็บใน array
- Time: Insert O(log n), Extract-Min O(log n)

## Applications:
- Top K elements
- Merge K sorted lists
- Dijkstra's shortest path
- Task prioritization""",
    tutorial_type="priorityqueue"
)

toc_cell = create_markdown_cell("""## สารบัญ

### Part 1: Basics
- 1.1 Priority Queue concept
- 1.2 heapq library
- 1.3 Min-heap vs Max-heap
- 1.4 Basic operations

### Part 2: Heap Internals
- 2.1 Heap structure
- 2.2 Time Complexity
- 2.3 Array representation

### Part 3: Applications
- 3.1 Top K elements
- 3.2 Merge K sorted lists
- 3.3 Dijkstra preview

### Part 4: Summary

---
""")

nb['cells'].append(toc_cell)
save_notebook(nb, "PriorityQueue_Tutorial.ipynb")

print("Created PriorityQueue_Tutorial.ipynb")
print(f"Total cells: {len(nb['cells'])}")
