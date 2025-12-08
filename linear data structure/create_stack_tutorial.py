"""
Create base Stack Tutorial notebook
Phase 2: Stack Tutorial - Base Structure
"""

import sys
sys.path.append('.')
from tutorial_utils import create_base_notebook, save_notebook, create_markdown_cell

# สร้าง base notebook
nb = create_base_notebook(
    title="บทเรียน: Stack (สแต็ก)",
    description="""เรียนรู้เกี่ยวกับ Stack - โครงสร้างข้อมูลแบบ LIFO (Last-In-First-Out)

## สิ่งที่จะได้เรียนรู้:
- **Level 1 (Basics)**: Stack Operations, `collections.deque`, Implementation Methods
- **Level 2 (Intermediate)**: Time Complexity, Performance Benchmarks, Real-world Examples
- **Level 3 (Advanced)**: Expression Evaluation, DFS, Backtracking, Advanced Applications

## สาระสำคัญ:
- Stack คือโครงสร้างข้อมูลที่ทำงานแบบ LIFO (เข้าทีหลัง ออกก่อน)
- Operations หลัก: Push, Pop, Peek, IsEmpty
- Python ใช้ `collections.deque` เป็น Stack ที่มีประสิทธิภาพ O(1)
- Applications: Expression Evaluation, Bracket Matching, DFS, Undo/Redo, Function Call Stack

## เหมาะสำหรับ:
- ผู้ที่ต้องการเข้าใจ Stack พื้นฐานและการใช้งาน
- ผู้ที่ต้องการใช้ `collections.deque` อย่างมีประสิทธิภาพ
- ผู้ที่เตรียมตัวสอบสัมภาษณ์งาน (DFS, Expression Evaluation)""",
    tutorial_type="stack"
)

# เพิ่ม table of contents
toc_cell = create_markdown_cell("""## สารบัญ

### Part 0: Setup & Introduction
- 0.1 Introduction
- 0.2 What is Stack?
- 0.3 LIFO Principle
- 0.4 Connection to LinkedList
- 0.5 Why Stack Matters?

### Part 1: Level 1 - Basics (พื้นฐาน)
- 1.1 Stack Operations (Push, Pop, Peek, IsEmpty)
- 1.2 Implementation 1: collections.deque (Recommended)
- 1.3 Implementation 2: list (append/pop)
- 1.4 Implementation 3: Custom LinkedList Stack
- 1.5 Comparison & Best Practices
- 1.6 Practice Exercises

### Part 2: Level 2 - Intermediate (ระดับกลาง)
- 2.1 Time Complexity Analysis
- 2.2 Performance Benchmarks (deque vs list vs custom)
- 2.3 Internal Implementation Details
- 2.4 Real-world Examples
  - Function Call Stack
  - Browser History (Back button)
  - Undo/Redo Operations
  - Syntax Validation

### Part 3: Level 3 - Advanced (ขั้นสูง)
- 3.1 Expression Evaluation
  - Infix to Postfix Conversion
  - Infix to Prefix Conversion
  - Postfix Evaluation
  - Calculator Implementation
- 3.2 Bracket Matching Algorithm
- 3.3 Depth-First Search (DFS)
  - Graph Traversal
  - Tree Traversal
- 3.4 Backtracking Algorithms
  - N-Queens Problem
  - Maze Solving
  - Subset Generation
- 3.5 Function Call Stack & Recursion

### Part 4: PlantUML Flowcharts
- 4.1 Push/Pop Operations
- 4.2 Expression Evaluation
- 4.3 Bracket Matching
- 4.4 DFS Traversal
- 4.5 Backtracking

### Part 5: Comparison & Best Practices
- 5.1 Stack vs Other Data Structures
- 5.2 When to Use Stack
- 5.3 Common Patterns
- 5.4 Decision Tree

### Part 6: Summary & Exercises
- 6.1 Summary
- 6.2 Exercises with Solutions
- 6.3 Additional Resources

---
""")

nb['cells'].append(toc_cell)

# Save notebook
output_file = "Stack_Tutorial.ipynb"
save_notebook(nb, output_file)

print(f"Created {output_file}")
print(f"Total cells: {len(nb['cells'])}")
print("\nNext steps:")
print("1. Run: python add_stack_basics.py")
print("2. Run: python add_stack_intermediate.py")
print("3. Run: python add_stack_advanced.py")
print("4. Run: python add_stack_final.py")
