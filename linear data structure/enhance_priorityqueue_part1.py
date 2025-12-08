"""Enhance PriorityQueue Tutorial - Part 0-1: Introduction & Basics"""
import json

with open('PriorityQueue_Tutorial.ipynb', 'r', encoding='utf-8') as f:
    nb = json.load(f)

# Insert after TOC (after cell 2)
insert_position = 3

new_cells = [
    {
        "cell_type": "markdown",
        "metadata": {},
        "source": [
            "---\n# Part 0: Introduction\n---"
        ]
    },
    {
        "cell_type": "markdown",
        "metadata": {},
        "source": [
            "## 0.1 Why Priority Queue?\n\n"
            "**Problem with Regular Queue:**\n"
            "- FIFO: First come, first served\n"
            "- ไม่สามารถจัดการ priority ได้\n\n"
            "**Real-world Scenarios:**\n"
            "- 🏥 **Hospital ER:** ผู้ป่วยวิกฤติต้องได้รับการรักษาก่อน (ไม่ใช่คนมาก่อน)\n"
            "- 🖨️ **Print Queue:** งานสำคัญพิมพ์ก่อน\n"
            "- 💻 **CPU Scheduling:** Process ที่มี priority สูงทำงานก่อน\n"
            "- 📧 **Email Server:** Email สำคัญส่งก่อน\n\n"
            "**Priority Queue จัดการปัญหานี้ได้!**"
        ]
    },
    {
        "cell_type": "markdown",
        "metadata": {},
        "source": [
            "## 0.2 Visual Comparison\n\n"
            "**Regular Queue (FIFO):**\n"
            "```\n"
            "Enqueue → [A(10), B(5), C(20), D(3)] → Dequeue\n"
            "          First-In                      First-Out\n"
            "Output: A, B, C, D (ตามลำดับเข้า)\n"
            "```\n\n"
            "**Priority Queue:**\n"
            "```\n"
            "Insert → [A(10), B(5), C(20), D(3)] → Extract\n"
            "         Priority: 20 > 10 > 5 > 3\n"
            "Output: C(20), A(10), B(5), D(3) (ตาม priority)\n"
            "```\n\n"
            "**Key Difference:** Priority Queue ไม่สนใจลำดับเวลา แต่สนใจ **priority value**"
        ]
    },
    {
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": [
            "# Demo: Regular Queue vs Priority Queue\n",
            "from collections import deque\n",
            "import heapq\n\n",
            "print('=== Regular Queue (FIFO) ===')\n",
            "queue = deque()\n",
            "items = [(10, 'Task A'), (5, 'Task B'), (20, 'Task C'), (3, 'Task D')]\n\n",
            "for priority, task in items:\n",
            "    queue.append((priority, task))\n",
            "    print(f'Enqueue: {task} (priority={priority})')\n\n",
            "print('\\nDequeue order:')\n",
            "while queue:\n",
            "    priority, task = queue.popleft()\n",
            "    print(f'  → {task} (priority={priority})')\n\n",
            "print('\\n=== Priority Queue ===')\n",
            "pq = []\n",
            "for priority, task in items:\n",
            "    # Negate for max-heap (higher priority first)\n",
            "    heapq.heappush(pq, (-priority, task))\n",
            "    print(f'Insert: {task} (priority={priority})')\n\n",
            "print('\\nExtract order:')\n",
            "while pq:\n",
            "    neg_priority, task = heapq.heappop(pq)\n",
            "    print(f'  → {task} (priority={-neg_priority})')\n\n",
            "print('\\n✓ Priority Queue จัดการตาม priority ไม่ใช่ตามลำดับเวลา!')"
        ]
    }
]

# Remove old Part 1 header (cell 3)
nb['cells'].pop(insert_position)

# Insert new cells
for i, cell in enumerate(new_cells):
    nb['cells'].insert(insert_position + i, cell)

with open('PriorityQueue_Tutorial.ipynb', 'w', encoding='utf-8') as f:
    json.dump(nb, f, ensure_ascii=False, indent=1)

print(f"Added {len(new_cells)} cells for Part 0")
print(f"Total cells: {len(nb['cells'])}")
print("\nNext: Run enhance_priorityqueue_part2.py for heap visualizations")
