"""
Create base LinkedList Tutorial notebook
Phase 2: LinkedList Tutorial - Base Structure
"""

import sys
sys.path.append('.')
from tutorial_utils import create_base_notebook, save_notebook, create_markdown_cell

# สร้าง base notebook
nb = create_base_notebook(
    title="บทเรียน: Linked List (ลิงค์ลิสต์)",
    description="""เรียนรู้เกี่ยวกับ Linked List - โครงสร้างข้อมูลเชิงเส้นแบบไดนามิก

## สิ่งที่จะได้เรียนรู้:
- **Level 1 (Basics)**: Node, Singly Linked List, Doubly Linked List, `collections.deque`
- **Level 2 (Intermediate)**: Time Complexity, Internal Implementation, Performance Benchmarks
- **Level 3 (Advanced)**: Cycle Detection, LRU Cache, Advanced Operations

## เหมาะสำหรับ:
- ผู้ที่ต้องการเข้าใจ Linked List พื้นฐาน
- ผู้ที่ต้องการใช้ `collections.deque` อย่างมีประสิทธิภาพ
- ผู้ที่เตรียมตัวสอบสัมภาษณ์งาน""",
    tutorial_type="linkedlist"
)

# เพิ่ม table of contents
toc_cell = create_markdown_cell("""## สารบัญ

### Part 0: Setup & Introduction
- 0.1 Introduction
- 0.2 What is Linked List?
- 0.3 Why Linked List?

### Part 1: Level 1 - Basics (พื้นฐาน)
- 1.1 Node และ Link Concept
- 1.2 Singly Linked List
- 1.3 collections.deque - Linked List ของ Python
- 1.4 Doubly Linked List
- 1.5 Practice Exercises

### Part 2: Level 2 - Intermediate (ระดับกลาง)
- 2.1 Time Complexity Analysis
- 2.2 Internal Implementation Details
- 2.3 Performance Benchmarks
- 2.4 Real-world Examples

### Part 3: Level 3 - Advanced (ขั้นสูง)
- 3.1 Advanced Operations
- 3.2 Cycle Detection (Floyd's Algorithm)
- 3.3 LRU Cache Implementation
- 3.4 Algorithm Applications

### Part 4: Comparison & Best Practices
- 4.1 LinkedList vs Array
- 4.2 When to Use Linked List
- 4.3 Common Patterns
- 4.4 Performance Decision Tree

### Part 5: Summary & Exercises
- 5.1 Summary
- 5.2 Exercises
- 5.3 Additional Resources

---
""")

nb['cells'].append(toc_cell)

# Save notebook
output_file = "LinkedList_Tutorial.ipynb"
save_notebook(nb, output_file)

print(f"Created {output_file}")
print(f"Total cells: {len(nb['cells'])}")
print("\nNext steps:")
print("1. Run: python add_linkedlist_basics.py")
print("2. Run: python add_linkedlist_intermediate.py")
print("3. Run: python add_linkedlist_advanced.py")
print("4. Run: python add_linkedlist_final.py")
