"""
Enhance Queue Tutorial - Add missing sections
- Visualizations
- Circular Queue
- Real-world Examples
- Performance Comparisons
- Queue vs Stack
"""

import json

with open('Queue_Tutorial.ipynb', 'r', encoding='utf-8') as f:
    nb = json.load(f)

# Remove old cells (keep first 3: title, imports, TOC)
nb['cells'] = nb['cells'][:3]

enhancement_cells = []

# ==========================================
# Part 0: Introduction
# ==========================================

enhancement_cells.append({
    "cell_type": "markdown",
    "metadata": {},
    "source": [
        "---\n",
        "\n",
        "# Part 0: Introduction\n",
        "\n",
        "---"
    ]
})

enhancement_cells.append({
    "cell_type": "markdown",
    "metadata": {},
    "source": [
        "## 0.1 What is Queue?\n",
        "\n",
        "### FIFO Principle (First-In-First-Out)\n",
        "\n",
        "**Queue (คิว)** = โครงสร้างข้อมูลที่ทำงานแบบ **FIFO**\n",
        "\n",
        "```\n",
        "คิวซื้อของ:\n",
        "คนมาก่อน → ซื้อก่อน → ออกก่อน\n",
        "คนมาทีหลัง → รอ → ซื้อทีหลัง\n",
        "```\n",
        "\n",
        "### Real-world Examples:\n",
        "- 🎫 คิวซื้อตั๋ว\n",
        "- 🖨️ Print Queue (เอกสารพิมพ์ทีละชิ้น)\n",
        "- 📞 Call Center (โทรมาก่อนรับก่อน)\n",
        "- 🚗 Traffic Light (รถคันหน้าไปก่อน)\n",
        "- 💻 Task Scheduling (งานเข้ามาก่อนทำก่อน)"
    ]
})

enhancement_cells.append({
    "cell_type": "markdown",
    "metadata": {},
    "source": [
        "## 0.2 Queue vs Stack\n",
        "\n",
        "### ความแตกต่างหลัก:\n",
        "\n",
        "| Feature | Stack (LIFO) | Queue (FIFO) |\n",
        "|---------|--------------|---------------|\n",
        "| **Order** | Last-In-First-Out | First-In-First-Out |\n",
        "| **Add** | Push to **top** | Enqueue to **rear** |\n",
        "| **Remove** | Pop from **top** | Dequeue from **front** |\n",
        "| **Access** | Top only | Front only |\n",
        "| **Analogy** | กองจาน (หยิบบนสุด) | คิว (คนหน้าสุดออกก่อน) |\n",
        "| **Use Case** | Undo, DFS, Backtrack | BFS, Scheduling, Buffer |\n",
        "\n",
        "### Visual Comparison:\n",
        "\n",
        "```\n",
        "Stack (LIFO):\n",
        "Push 1, 2, 3\n",
        "Pop → 3, 2, 1 (reverse order)\n",
        "\n",
        "Queue (FIFO):\n",
        "Enqueue 1, 2, 3\n",
        "Dequeue → 1, 2, 3 (same order)\n",
        "```"
    ]
})

# ==========================================
# Part 1: Basics (Enhanced)
# ==========================================

enhancement_cells.append({
    "cell_type": "markdown",
    "metadata": {},
    "source": [
        "---\n",
        "\n",
        "# Part 1: Level 1 - Basics\n",
        "\n",
        "---"
    ]
})

enhancement_cells.append({
    "cell_type": "markdown",
    "metadata": {},
    "source": [
        "## 1.1 Queue Operations\n",
        "\n",
        "### Core Operations:\n",
        "\n",
        "| Operation | Description | Time Complexity |\n",
        "|-----------|-------------|----------------|\n",
        "| **enqueue(item)** | เพิ่มข้อมูลเข้าท้ายคิว (rear) | O(1) |\n",
        "| **dequeue()** | นำข้อมูลออกจากหน้าคิว (front) | O(1) |\n",
        "| **front()/peek()** | ดูข้อมูลหน้าคิวโดยไม่นำออก | O(1) |\n",
        "| **rear()** | ดูข้อมูลท้ายคิว | O(1) |\n",
        "| **is_empty()** | ตรวจสอบว่าคิวว่างหรือไม่ | O(1) |\n",
        "| **size()** | นับจำนวนข้อมูลในคิว | O(1) |\n",
        "\n",
        "### Structure:\n",
        "```\n",
        "Front → [10] [20] [30] [40] ← Rear\n",
        "         ↑                  ↑\n",
        "    Dequeue here      Enqueue here\n",
        "```"
    ]
})

enhancement_cells.append({
    "cell_type": "code",
    "execution_count": None,
    "metadata": {},
    "outputs": [],
    "source": [
        "import matplotlib.pyplot as plt\n",
        "import matplotlib.patches as patches\n",
        "\n",
        "def visualize_queue(data_list, title=\"Queue (FIFO)\", highlight_front=False, highlight_rear=False):\n",
        "    \"\"\"\n",
        "    Visualize queue horizontally (left to right)\n",
        "    Front is on the left, Rear is on the right\n",
        "    \"\"\"\n",
        "    fig, ax = plt.subplots(figsize=(12, 4))\n",
        "    \n",
        "    if not data_list:\n",
        "        ax.text(0.5, 0.5, 'Empty Queue', ha='center', va='center',\n",
        "               fontsize=16, style='italic', color='gray')\n",
        "        ax.set_xlim(0, 1)\n",
        "        ax.set_ylim(0, 1)\n",
        "        ax.axis('off')\n",
        "        ax.set_title(title, fontsize=14, fontweight='bold')\n",
        "        return\n",
        "    \n",
        "    box_width = 1.5\n",
        "    box_height = 0.8\n",
        "    \n",
        "    for i, val in enumerate(data_list):\n",
        "        x_pos = i * box_width\n",
        "        \n",
        "        # Color: Front = green, Rear = red, others = blue\n",
        "        if i == 0 and highlight_front:\n",
        "            color = 'lightgreen'\n",
        "        elif i == len(data_list) - 1 and highlight_rear:\n",
        "            color = 'lightcoral'\n",
        "        else:\n",
        "            color = 'lightblue'\n",
        "        \n",
        "        rect = patches.Rectangle((x_pos, 0), box_width - 0.1, box_height,\n",
        "                                linewidth=2, edgecolor='black', facecolor=color)\n",
        "        ax.add_patch(rect)\n",
        "        \n",
        "        ax.text(x_pos + (box_width - 0.1) / 2, box_height / 2, str(val),\n",
        "               ha='center', va='center', fontsize=14, fontweight='bold')\n",
        "    \n",
        "    # Labels\n",
        "    ax.text(-0.5, box_height / 2, 'Front →', ha='right', va='center',\n",
        "           fontsize=12, color='green', fontweight='bold')\n",
        "    ax.text((len(data_list) - 1) * box_width + box_width / 2, -0.3,\n",
        "           '← Rear', ha='center', fontsize=12, color='red', fontweight='bold')\n",
        "    \n",
        "    # Arrows\n",
        "    ax.annotate('Dequeue', xy=(-0.2, box_height + 0.3), xytext=(-0.2, box_height + 0.6),\n",
        "               arrowprops=dict(arrowstyle='->', color='green', lw=2),\n",
        "               ha='center', fontsize=10, color='green', fontweight='bold')\n",
        "    \n",
        "    ax.annotate('Enqueue', xy=((len(data_list) - 1) * box_width + box_width/2, box_height + 0.3),\n",
        "               xytext=((len(data_list) - 1) * box_width + box_width/2, box_height + 0.6),\n",
        "               arrowprops=dict(arrowstyle='->', color='red', lw=2),\n",
        "               ha='center', fontsize=10, color='red', fontweight='bold')\n",
        "    \n",
        "    ax.set_xlim(-1.5, len(data_list) * box_width + 0.5)\n",
        "    ax.set_ylim(-0.8, box_height + 1)\n",
        "    ax.axis('off')\n",
        "    ax.set_title(title, fontsize=14, fontweight='bold')\n",
        "    \n",
        "    plt.tight_layout()\n",
        "\n",
        "# Example\n",
        "queue_data = [10, 20, 30, 40]\n",
        "visualize_queue(queue_data, \"Queue Visualization\", highlight_front=True, highlight_rear=True)\n",
        "plt.show()\n",
        "\n",
        "print(\"\\n💡 Key Points:\")\n",
        "print(\"- Front (10) = ออกก่อน (Dequeue)\")\n",
        "print(\"- Rear (40) = เข้าทีหลัง (Enqueue)\")\n",
        "print(\"- FIFO: First-In-First-Out\")"
    ]
})

enhancement_cells.append({
    "cell_type": "markdown",
    "metadata": {},
    "source": [
        "## 1.2 Implementation 1: collections.deque (✅ Recommended)\n",
        "\n",
        "### ทำไมใช้ deque?\n",
        "\n",
        "**collections.deque (Double-Ended Queue)** เหมาะสำหรับ Queue เพราะ:\n",
        "\n",
        "1. ✅ **O(1) ทั้ง enqueue และ dequeue**\n",
        "2. ✅ **Thread-safe** operations\n",
        "3. ✅ **Memory efficient** - ไม่มี over-allocation\n",
        "4. ✅ **Designed for both ends** - สามารถเพิ่ม/ลบทั้งสองข้าง\n",
        "\n",
        "### Queue Operations with deque:\n",
        "\n",
        "| Queue Operation | deque Method | Time |\n",
        "|----------------|--------------|------|\n",
        "| enqueue(item) | `append(item)` | O(1) |\n",
        "| dequeue() | `popleft()` | O(1) |\n",
        "| front() | `[0]` | O(1) |\n",
        "| rear() | `[-1]` | O(1) |\n",
        "| is_empty() | `len(queue) == 0` | O(1) |\n",
        "| size() | `len(queue)` | O(1) |"
    ]
})

enhancement_cells.append({
    "cell_type": "code",
    "execution_count": None,
    "metadata": {},
    "outputs": [],
    "source": [
        "from collections import deque\n",
        "\n",
        "# Create queue\n",
        "queue = deque()\n",
        "\n",
        "print(\"=\" * 60)\n",
        "print(\"Queue Operations with collections.deque\")\n",
        "print(\"=\" * 60)\n",
        "\n",
        "# Enqueue operations\n",
        "print(\"\\n1. Enqueue Operations:\")\n",
        "for val in [10, 20, 30, 40]:\n",
        "    queue.append(val)  # Enqueue at rear\n",
        "    print(f\"   Enqueue {val} → Queue: {list(queue)}\")\n",
        "\n",
        "visualize_queue(list(queue), \"After Enqueue Operations\")\n",
        "plt.show()\n",
        "\n",
        "# Front/Rear operations\n",
        "print(f\"\\n2. Front: {queue[0]} (will dequeue first)\")\n",
        "print(f\"   Rear: {queue[-1]} (last to dequeue)\")\n",
        "print(f\"   Size: {len(queue)}\")\n",
        "\n",
        "# Dequeue operations\n",
        "print(\"\\n3. Dequeue Operations:\")\n",
        "for _ in range(2):\n",
        "    val = queue.popleft()  # Dequeue from front\n",
        "    print(f\"   Dequeue {val} → Remaining: {list(queue)}\")\n",
        "\n",
        "visualize_queue(list(queue), \"After 2 Dequeues\")\n",
        "plt.show()\n",
        "\n",
        "# Check empty\n",
        "print(f\"\\n4. Is empty? {len(queue) == 0}\")\n",
        "print(f\"   Size: {len(queue)}\")\n",
        "\n",
        "print(\"\\n\" + \"=\" * 60)\n",
        "print(\"✅ deque: Perfect for Queue with O(1) operations!\")\n",
        "print(\"=\" * 60)"
    ]
})

enhancement_cells.append({
    "cell_type": "markdown",
    "metadata": {},
    "source": [
        "## 1.3 Implementation 2: list (❌ NOT Recommended)\n",
        "\n",
        "### ทำไม list ไม่เหมาะสำหรับ Queue?\n",
        "\n",
        "**Problem:** `list.pop(0)` เป็น **O(n)** เพราะต้องเลื่อนข้อมูลทั้งหมด!\n",
        "\n",
        "```python\n",
        "# เมื่อ pop(0)\n",
        "Before: [10, 20, 30, 40, 50]\n",
        "         ↓   ↓   ↓   ↓   ↓\n",
        "After:  [20, 30, 40, 50]\n",
        "        ← ← ← ← (เลื่อนทุกตัว)\n",
        "```\n",
        "\n",
        "### Performance Impact:\n",
        "\n",
        "| Size | deque.popleft() | list.pop(0) |\n",
        "|------|-----------------|-------------|\n",
        "| 1,000 | ~0.0001s | ~0.001s |\n",
        "| 10,000 | ~0.001s | ~0.1s |\n",
        "| 100,000 | ~0.01s | ~10s |\n",
        "\n",
        "**Conclusion:** ❌ **ห้ามใช้ list สำหรับ Queue!**"
    ]
})

enhancement_cells.append({
    "cell_type": "code",
    "execution_count": None,
    "metadata": {},
    "outputs": [],
    "source": [
        "import time\n",
        "import matplotlib.pyplot as plt\n",
        "\n",
        "# Benchmark: deque vs list for queue operations\n",
        "sizes = [1000, 2000, 5000, 10000, 20000]\n",
        "times_deque = []\n",
        "times_list = []\n",
        "\n",
        "print(\"Running performance benchmark...\")\n",
        "print(\"This will show why list.pop(0) is BAD for Queue\\n\")\n",
        "\n",
        "for size in sizes:\n",
        "    print(f\"Testing size: {size:,}\")\n",
        "    \n",
        "    # deque - O(1)\n",
        "    q = deque()\n",
        "    start = time.time()\n",
        "    for i in range(size):\n",
        "        q.append(i)\n",
        "    for i in range(size):\n",
        "        q.popleft()\n",
        "    times_deque.append(time.time() - start)\n",
        "    \n",
        "    # list - O(n)\n",
        "    q = []\n",
        "    start = time.time()\n",
        "    for i in range(size):\n",
        "        q.append(i)\n",
        "    for i in range(size):\n",
        "        q.pop(0)  # This is SLOW!\n",
        "    times_list.append(time.time() - start)\n",
        "\n",
        "# Visualize\n",
        "plt.figure(figsize=(12, 6))\n",
        "plt.plot(sizes, times_deque, 'o-', label='deque.popleft() - O(1)', \n",
        "         linewidth=2, markersize=10, color='green')\n",
        "plt.plot(sizes, times_list, 's-', label='list.pop(0) - O(n)', \n",
        "         linewidth=2, markersize=10, color='red')\n",
        "\n",
        "plt.xlabel('Queue Size (n)', fontsize=12)\n",
        "plt.ylabel('Time (seconds)', fontsize=12)\n",
        "plt.title('Queue Performance: deque vs list', fontsize=14, fontweight='bold')\n",
        "plt.legend(fontsize=12)\n",
        "plt.grid(True, alpha=0.3)\n",
        "plt.tight_layout()\n",
        "plt.show()\n",
        "\n",
        "print(\"\\n\" + \"=\" * 60)\n",
        "print(\"Performance Summary:\")\n",
        "print(\"=\" * 60)\n",
        "for i, size in enumerate(sizes):\n",
        "    speedup = times_list[i] / times_deque[i]\n",
        "    print(f\"Size {size:,}: deque is {speedup:.1f}x FASTER than list\")\n",
        "\n",
        "print(\"\\n💡 Conclusion:\")\n",
        "print(\"❌ DON'T use list for Queue\")\n",
        "print(\"✅ ALWAYS use deque for Queue\")\n",
        "print(\"=\" * 60)"
    ]
})

enhancement_cells.append({
    "cell_type": "markdown",
    "metadata": {},
    "source": [
        "## 1.4 Implementation 3: Circular Queue\n",
        "\n",
        "### What is Circular Queue?\n",
        "\n",
        "**Circular Queue** = Queue ที่มี fixed size และใช้พื้นที่แบบวนกลับ\n",
        "\n",
        "```\n",
        "Regular Queue:\n",
        "[1][2][3][ ][ ]  → เมื่อ dequeue หลายครั้ง พื้นที่ข้างหน้าว่าง\n",
        "   ↑Front\n",
        "\n",
        "Circular Queue:\n",
        "[5][6][3][4]  → ใช้พื้นที่วนกลับ (3,4 = old, 5,6 = new)\n",
        "      ↑Front  ↑Rear\n",
        "```\n",
        "\n",
        "### Use Cases:\n",
        "- 🔧 **Embedded Systems** - Fixed memory buffer\n",
        "- 📡 **Network Buffers** - Packet queue\n",
        "- 🎮 **Game Development** - Event queue\n",
        "- 💽 **OS Scheduling** - Round-robin\n",
        "\n",
        "### Time Complexity:\n",
        "- Enqueue: O(1)\n",
        "- Dequeue: O(1)\n",
        "- Space: O(capacity) - fixed"
    ]
})

enhancement_cells.append({
    "cell_type": "code",
    "execution_count": None,
    "metadata": {},
    "outputs": [],
    "source": [
        "class CircularQueue:\n",
        "    \"\"\"\n",
        "    Circular Queue implementation using fixed-size array\n",
        "    \n",
        "    Time: O(1) for all operations\n",
        "    Space: O(capacity)\n",
        "    \"\"\"\n",
        "    \n",
        "    def __init__(self, capacity):\n",
        "        self.capacity = capacity\n",
        "        self.queue = [None] * capacity\n",
        "        self.front = -1\n",
        "        self.rear = -1\n",
        "        self.size = 0\n",
        "    \n",
        "    def is_empty(self):\n",
        "        \"\"\"Check if queue is empty\"\"\"\n",
        "        return self.size == 0\n",
        "    \n",
        "    def is_full(self):\n",
        "        \"\"\"Check if queue is full\"\"\"\n",
        "        return self.size == self.capacity\n",
        "    \n",
        "    def enqueue(self, item):\n",
        "        \"\"\"Add item to rear - O(1)\"\"\"\n",
        "        if self.is_full():\n",
        "            raise OverflowError(\"Queue is full\")\n",
        "        \n",
        "        if self.is_empty():\n",
        "            self.front = 0\n",
        "            self.rear = 0\n",
        "        else:\n",
        "            self.rear = (self.rear + 1) % self.capacity  # Circular\n",
        "        \n",
        "        self.queue[self.rear] = item\n",
        "        self.size += 1\n",
        "    \n",
        "    def dequeue(self):\n",
        "        \"\"\"Remove item from front - O(1)\"\"\"\n",
        "        if self.is_empty():\n",
        "            raise IndexError(\"Queue is empty\")\n",
        "        \n",
        "        item = self.queue[self.front]\n",
        "        self.queue[self.front] = None  # Clear\n",
        "        \n",
        "        if self.size == 1:\n",
        "            self.front = -1\n",
        "            self.rear = -1\n",
        "        else:\n",
        "            self.front = (self.front + 1) % self.capacity  # Circular\n",
        "        \n",
        "        self.size -= 1\n",
        "        return item\n",
        "    \n",
        "    def get_front(self):\n",
        "        \"\"\"View front element\"\"\"\n",
        "        if self.is_empty():\n",
        "            return None\n",
        "        return self.queue[self.front]\n",
        "    \n",
        "    def display(self):\n",
        "        \"\"\"Display queue state\"\"\"\n",
        "        return [self.queue[i] for i in range(self.capacity)]\n",
        "\n",
        "# Test Circular Queue\n",
        "print(\"=\" * 60)\n",
        "print(\"Circular Queue Demo (capacity = 5)\")\n",
        "print(\"=\" * 60)\n",
        "\n",
        "cq = CircularQueue(5)\n",
        "\n",
        "# Enqueue\n",
        "print(\"\\n1. Enqueue 5 items:\")\n",
        "for val in [10, 20, 30, 40, 50]:\n",
        "    cq.enqueue(val)\n",
        "    print(f\"   Enqueue {val} → Array: {cq.display()}, Front={cq.front}, Rear={cq.rear}\")\n",
        "\n",
        "print(f\"\\n   Queue is now FULL: {cq.is_full()}\")\n",
        "\n",
        "# Dequeue\n",
        "print(\"\\n2. Dequeue 2 items:\")\n",
        "for _ in range(2):\n",
        "    val = cq.dequeue()\n",
        "    print(f\"   Dequeue {val} → Array: {cq.display()}, Front={cq.front}, Rear={cq.rear}\")\n",
        "\n",
        "# Enqueue again (circular wrap)\n",
        "print(\"\\n3. Enqueue 2 more items (circular wrap):\")\n",
        "for val in [60, 70]:\n",
        "    cq.enqueue(val)\n",
        "    print(f\"   Enqueue {val} → Array: {cq.display()}, Front={cq.front}, Rear={cq.rear}\")\n",
        "\n",
        "print(\"\\n💡 Notice: Items 60, 70 wrapped around to positions 0, 1!\")\n",
        "print(\"   This is the 'circular' nature of the queue.\")\n",
        "\n",
        "print(\"\\n\" + \"=\" * 60)\n",
        "print(\"✅ Circular Queue: Efficient fixed-size queue!\")\n",
        "print(\"=\" * 60)"
    ]
})

enhancement_cells.append({
    "cell_type": "markdown",
    "metadata": {},
    "source": [
        "## 1.5 Comparison: deque vs list vs Circular Queue\n",
        "\n",
        "### Performance Comparison:\n",
        "\n",
        "| Feature | deque | list | Circular Queue |\n",
        "|---------|-------|------|----------------|\n",
        "| **Enqueue** | O(1) | O(1) | O(1) |\n",
        "| **Dequeue** | O(1) | **O(n)** ⚠️ | O(1) |\n",
        "| **Memory** | Dynamic | Dynamic | **Fixed** |\n",
        "| **Overflow** | No | No | **Yes** |\n",
        "| **Thread-safe** | Yes | No | No |\n",
        "| **Use Case** | **General purpose** | ❌ Don't use | Embedded/Fixed size |\n",
        "\n",
        "### แนะนำ:\n",
        "\n",
        "1. **✅ Use deque** (Best for most cases):\n",
        "   ```python\n",
        "   from collections import deque\n",
        "   queue = deque()\n",
        "   ```\n",
        "\n",
        "2. **❌ Don't use list** for Queue:\n",
        "   ```python\n",
        "   # BAD: O(n) for pop(0)\n",
        "   queue = []\n",
        "   queue.pop(0)  # Slow!\n",
        "   ```\n",
        "\n",
        "3. **📚 Use Circular Queue** when:\n",
        "   - Fixed memory constraint\n",
        "   - Embedded systems\n",
        "   - Need bounded buffer"
    ]
})

enhancement_cells.append({
    "cell_type": "code",
    "execution_count": None,
    "metadata": {},
    "outputs": [],
    "source": [
        "import pandas as pd\n",
        "\n",
        "# Comparison table\n",
        "comparison_data = {\n",
        "    'Operation': ['Enqueue', 'Dequeue', 'Front', 'Is Empty', 'Memory', 'Best For'],\n",
        "    'deque': ['O(1)', 'O(1)', 'O(1)', 'O(1)', 'Dynamic', 'General use'],\n",
        "    'list': ['O(1)', 'O(n) ❌', 'O(1)', 'O(1)', 'Dynamic', 'Never for Queue'],\n",
        "    'Circular': ['O(1)', 'O(1)', 'O(1)', 'O(1)', 'Fixed', 'Bounded buffer']\n",
        "}\n",
        "\n",
        "df = pd.DataFrame(comparison_data)\n",
        "\n",
        "print(\"\\n\" + \"=\" * 70)\n",
        "print(\"Queue Implementation Comparison\")\n",
        "print(\"=\" * 70)\n",
        "print(df.to_string(index=False))\n",
        "print(\"\\n\" + \"=\" * 70)\n",
        "\n",
        "print(\"\\n🏆 Winner for General Use: collections.deque\")\n",
        "print(\"\\nReasons:\")\n",
        "print(\"✅ O(1) for both enqueue and dequeue\")\n",
        "print(\"✅ Thread-safe operations\")\n",
        "print(\"✅ Memory efficient\")\n",
        "print(\"✅ Built-in and well-tested\")\n",
        "print(\"✅ No size limit (dynamic)\")"
    ]
})

# Add all cells
nb['cells'].extend(enhancement_cells)

# Save
with open('Queue_Tutorial.ipynb', 'w', encoding='utf-8') as f:
    json.dump(nb, f, ensure_ascii=False, indent=1)

print(f"\nAdded {len(enhancement_cells)} cells for Part 0-1")
print(f"Total cells so far: {len(nb['cells'])}")
print("\nNext: Run enhance_queue_part2.py for Part 2 (Real-world examples)")
