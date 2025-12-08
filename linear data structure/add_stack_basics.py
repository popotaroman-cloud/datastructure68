"""
Add Stack Basics (Part 1) to Stack Tutorial
- Stack Operations
- collections.deque implementation
- list implementation
- Custom LinkedList implementation
- Comparison
"""

import json

with open('Stack_Tutorial.ipynb', 'r', encoding='utf-8') as f:
    nb = json.load(f)

# Part 1 cells
basics_cells = []

# ==========================================
# Part 1: BASICS
# ==========================================

basics_cells.append({
    "cell_type": "markdown",
    "metadata": {},
    "source": [
        "---\n",
        "\n",
        "# Part 1: Level 1 - Basics (พื้นฐาน)\n",
        "\n",
        "---"
    ]
})

# 1.1 Stack Operations
basics_cells.append({
    "cell_type": "markdown",
    "metadata": {},
    "source": [
        "## 1.1 Stack Operations\n",
        "\n",
        "### LIFO Principle (Last-In-First-Out)\n",
        "\n",
        "Stack เป็นโครงสร้างข้อมูลที่ทำงานแบบ **LIFO** - ข้อมูลที่เข้ามาทีหลังจะออกก่อน\n",
        "\n",
        "**เปรียบเทียบ:**\n",
        "```\n",
        "เหมือนกองจาน:\n",
        "- เพิ่มจานใหม่ → วางบนสุด (Push)\n",
        "- หยิบจาน → หยิบจากบนสุด (Pop)\n",
        "- ดูจานบนสุด → Peek (ไม่หยิบออก)\n",
        "```\n",
        "\n",
        "### Operations หลัก:\n",
        "\n",
        "| Operation | Description | Time Complexity |\n",
        "|-----------|-------------|----------------|\n",
        "| **push(item)** | เพิ่มข้อมูลเข้า stack (ที่ top) | O(1) |\n",
        "| **pop()** | นำข้อมูลออกจาก stack (จาก top) | O(1) |\n",
        "| **peek()/top()** | ดูข้อมูลบนสุดโดยไม่นำออก | O(1) |\n",
        "| **is_empty()** | ตรวจสอบว่า stack ว่างหรือไม่ | O(1) |\n",
        "| **size()** | นับจำนวนข้อมูลใน stack | O(1) |"
    ]
})

basics_cells.append({
    "cell_type": "code",
    "execution_count": None,
    "metadata": {},
    "outputs": [],
    "source": [
        "# Visualize Stack LIFO Principle\n",
        "import matplotlib.pyplot as plt\n",
        "import matplotlib.patches as patches\n",
        "\n",
        "def visualize_stack(data_list, title=\"Stack (LIFO)\"):\n",
        "    \"\"\"\n",
        "    Visualize stack vertically (bottom to top)\n",
        "    \"\"\"\n",
        "    fig, ax = plt.subplots(figsize=(8, 6))\n",
        "    \n",
        "    if not data_list:\n",
        "        ax.text(0.5, 0.5, 'Empty Stack', ha='center', va='center',\n",
        "               fontsize=16, style='italic', color='gray')\n",
        "        ax.set_xlim(0, 1)\n",
        "        ax.set_ylim(0, 1)\n",
        "        ax.axis('off')\n",
        "        ax.set_title(title, fontsize=14, fontweight='bold')\n",
        "        return\n",
        "    \n",
        "    # Draw stack vertically\n",
        "    box_height = 0.6\n",
        "    box_width = 3\n",
        "    \n",
        "    for i, val in enumerate(data_list):\n",
        "        y_pos = i * box_height\n",
        "        \n",
        "        # Highlight top element\n",
        "        color = 'lightcoral' if i == len(data_list) - 1 else 'lightblue'\n",
        "        \n",
        "        rect = patches.Rectangle((0, y_pos), box_width, box_height,\n",
        "                                linewidth=2, edgecolor='black',\n",
        "                                facecolor=color)\n",
        "        ax.add_patch(rect)\n",
        "        \n",
        "        # Add value text\n",
        "        ax.text(box_width/2, y_pos + box_height/2, str(val),\n",
        "               ha='center', va='center', fontsize=14, fontweight='bold')\n",
        "    \n",
        "    # Add labels\n",
        "    ax.text(-0.5, 0 + box_height/2, 'Bottom →', ha='right', va='center',\n",
        "           fontsize=11, style='italic', color='blue')\n",
        "    ax.text(-0.5, (len(data_list)-1) * box_height + box_height/2,\n",
        "           'Top →', ha='right', va='center',\n",
        "           fontsize=11, style='italic', color='red', fontweight='bold')\n",
        "    \n",
        "    # Add operation arrows\n",
        "    top_y = len(data_list) * box_height\n",
        "    ax.annotate('Push here', xy=(box_width/2, top_y), \n",
        "               xytext=(box_width/2, top_y + 0.8),\n",
        "               arrowprops=dict(arrowstyle='->', color='green', lw=2),\n",
        "               ha='center', fontsize=10, color='green', fontweight='bold')\n",
        "    \n",
        "    ax.set_xlim(-1, box_width + 1)\n",
        "    ax.set_ylim(-0.5, len(data_list) * box_height + 1.5)\n",
        "    ax.axis('off')\n",
        "    ax.set_title(title, fontsize=14, fontweight='bold')\n",
        "    \n",
        "    plt.tight_layout()\n",
        "\n",
        "# Example\n",
        "stack_data = [10, 20, 30, 40]\n",
        "visualize_stack(stack_data, \"Stack Visualization (LIFO)\")\n",
        "plt.show()\n",
        "\n",
        "print(\"\\n💡 สังเกต:\")\n",
        "print(\"- Top (40) = ข้อมูลบนสุด → Pop ออกก่อน\")\n",
        "print(\"- Bottom (10) = ข้อมูลล่างสุด → Pop ออกทีหลังสุด\")\n",
        "print(\"- Push เพิ่มที่ Top เท่านั้น\")"
    ]
})

# 1.2 Implementation 1: collections.deque
basics_cells.append({
    "cell_type": "markdown",
    "metadata": {},
    "source": [
        "## 1.2 Implementation 1: collections.deque (✅ Recommended)\n",
        "\n",
        "### ทำไมใช้ deque เป็น Stack?\n",
        "\n",
        "**collections.deque (Double-Ended Queue)** เหมาะสำหรับ Stack เพราะ:\n",
        "\n",
        "1. ✅ **O(1) สำหรับทั้ง push และ pop** (ที่ทั้งสองข้าง)\n",
        "2. ✅ **Thread-safe** operations\n",
        "3. ✅ **Memory efficient** - ไม่มี over-allocation\n",
        "4. ✅ **Built-in methods** ใช้งานง่าย\n",
        "\n",
        "### Stack Operations with deque:\n",
        "\n",
        "| Stack Operation | deque Method | Time Complexity |\n",
        "|----------------|--------------|----------------|\n",
        "| push(item) | `append(item)` | O(1) |\n",
        "| pop() | `pop()` | O(1) |\n",
        "| peek() | `[-1]` or `[len-1]` | O(1) |\n",
        "| is_empty() | `len(deque) == 0` | O(1) |\n",
        "| size() | `len(deque)` | O(1) |"
    ]
})

basics_cells.append({
    "cell_type": "code",
    "execution_count": None,
    "metadata": {},
    "outputs": [],
    "source": [
        "from collections import deque\n",
        "\n",
        "# Create stack using deque\n",
        "stack = deque()\n",
        "\n",
        "print(\"=\" * 50)\n",
        "print(\"Stack Operations with collections.deque\")\n",
        "print(\"=\" * 50)\n",
        "\n",
        "# Push operations\n",
        "print(\"\\n1. Push Operations:\")\n",
        "for val in [10, 20, 30, 40]:\n",
        "    stack.append(val)  # Push\n",
        "    print(f\"   Push {val} → Stack: {list(stack)}\")\n",
        "\n",
        "visualize_stack(list(stack), \"After Push Operations\")\n",
        "plt.show()\n",
        "\n",
        "# Peek operation\n",
        "print(f\"\\n2. Peek: Top element = {stack[-1]} (ไม่ pop ออก)\")\n",
        "print(f\"   Stack ยังคงเป็น: {list(stack)}\")\n",
        "\n",
        "# Pop operations\n",
        "print(\"\\n3. Pop Operations:\")\n",
        "for _ in range(2):\n",
        "    popped = stack.pop()  # Pop\n",
        "    print(f\"   Pop → {popped}, Stack remaining: {list(stack)}\")\n",
        "\n",
        "visualize_stack(list(stack), \"After 2 Pop Operations\")\n",
        "plt.show()\n",
        "\n",
        "# Check empty\n",
        "print(f\"\\n4. Is empty? {len(stack) == 0}\")\n",
        "print(f\"   Size: {len(stack)}\")\n",
        "\n",
        "print(\"\\n\" + \"=\" * 50)\n",
        "print(\"✅ deque สำหรับ Stack: O(1) ทุก operation!\")\n",
        "print(\"=\" * 50)"
    ]
})

# 1.3 Implementation 2: list
basics_cells.append({
    "cell_type": "markdown",
    "metadata": {},
    "source": [
        "## 1.3 Implementation 2: list (append/pop)\n",
        "\n",
        "### ใช้ Python list เป็น Stack ได้หรือไม่?\n",
        "\n",
        "**ใช้ได้!** แต่มีข้อควรระวัง:\n",
        "\n",
        "#### ✅ ข้อดี:\n",
        "- `append()` และ `pop()` เป็น O(1) amortized\n",
        "- Built-in, ไม่ต้อง import\n",
        "- Syntax ง่าย\n",
        "\n",
        "#### ⚠️ ข้อเสีย:\n",
        "- **Over-allocation:** list จอง memory มากกว่าที่ใช้จริง\n",
        "- **Amortized O(1):** บางครั้งต้อง resize (O(n))\n",
        "- ไม่ thread-safe\n",
        "\n",
        "### การใช้งาน:\n",
        "\n",
        "```python\n",
        "stack = []           # Create\n",
        "stack.append(item)   # Push - O(1) amortized\n",
        "stack.pop()          # Pop - O(1)\n",
        "stack[-1]            # Peek - O(1)\n",
        "len(stack) == 0      # Is empty - O(1)\n",
        "```\n",
        "\n",
        "**⚠️ ห้าม:** `stack.pop(0)` หรือ `stack.insert(0, item)` → O(n)"
    ]
})

basics_cells.append({
    "cell_type": "code",
    "execution_count": None,
    "metadata": {},
    "outputs": [],
    "source": [
        "# Stack using list\n",
        "stack_list = []\n",
        "\n",
        "print(\"=\" * 50)\n",
        "print(\"Stack Operations with list\")\n",
        "print(\"=\" * 50)\n",
        "\n",
        "# Push\n",
        "print(\"\\n1. Push Operations:\")\n",
        "for val in [100, 200, 300]:\n",
        "    stack_list.append(val)\n",
        "    print(f\"   Push {val} → Stack: {stack_list}\")\n",
        "\n",
        "visualize_stack(stack_list, \"Stack with list\")\n",
        "plt.show()\n",
        "\n",
        "# Peek\n",
        "print(f\"\\n2. Peek: {stack_list[-1]}\")\n",
        "\n",
        "# Pop\n",
        "print(\"\\n3. Pop Operations:\")\n",
        "while stack_list:\n",
        "    print(f\"   Pop → {stack_list.pop()}\")\n",
        "\n",
        "print(f\"\\n4. Stack is now empty: {len(stack_list) == 0}\")\n",
        "\n",
        "print(\"\\n\" + \"=\" * 50)\n",
        "print(\"✅ list ก็ใช้ได้ แต่ deque ดีกว่า!\")\n",
        "print(\"=\" * 50)"
    ]
})

# 1.4 Implementation 3: Custom LinkedList Stack
basics_cells.append({
    "cell_type": "markdown",
    "metadata": {},
    "source": [
        "## 1.4 Implementation 3: Custom LinkedList Stack\n",
        "\n",
        "### ทำไมต้อง implement เอง?\n",
        "\n",
        "เพื่อ **เข้าใจ internal working** และ **ฝึกทักษะ**:\n",
        "\n",
        "#### Design Choices:\n",
        "- ใช้ **Singly Linked List**\n",
        "- **Push/Pop ที่ head** → O(1) (ไม่ต้องเดินไปหา tail)\n",
        "- เก็บ `top` pointer\n",
        "\n",
        "#### Structure:\n",
        "```\n",
        "top → [40] → [30] → [20] → [10] → None\n",
        "       ↑\n",
        "   Push/Pop ที่นี่\n",
        "```\n",
        "\n",
        "### Time Complexity:\n",
        "- Push: O(1)\n",
        "- Pop: O(1)\n",
        "- Peek: O(1)\n",
        "- Is Empty: O(1)"
    ]
})

basics_cells.append({
    "cell_type": "code",
    "execution_count": None,
    "metadata": {},
    "outputs": [],
    "source": [
        "# Node class for LinkedList\n",
        "class Node:\n",
        "    def __init__(self, data):\n",
        "        self.data = data\n",
        "        self.next = None\n",
        "\n",
        "class LinkedListStack:\n",
        "    \"\"\"\n",
        "    Stack implementation using Singly Linked List\n",
        "    Push/Pop at head for O(1) operations\n",
        "    \"\"\"\n",
        "    \n",
        "    def __init__(self):\n",
        "        self.top = None\n",
        "        self._size = 0\n",
        "    \n",
        "    def push(self, data):\n",
        "        \"\"\"\n",
        "        Push element to stack (at head)\n",
        "        Time: O(1)\n",
        "        \"\"\"\n",
        "        new_node = Node(data)\n",
        "        new_node.next = self.top  # Point to old top\n",
        "        self.top = new_node       # Update top\n",
        "        self._size += 1\n",
        "    \n",
        "    def pop(self):\n",
        "        \"\"\"\n",
        "        Pop element from stack (from head)\n",
        "        Time: O(1)\n",
        "        \"\"\"\n",
        "        if self.is_empty():\n",
        "            raise IndexError(\"Pop from empty stack\")\n",
        "        \n",
        "        popped_data = self.top.data\n",
        "        self.top = self.top.next  # Move top to next\n",
        "        self._size -= 1\n",
        "        return popped_data\n",
        "    \n",
        "    def peek(self):\n",
        "        \"\"\"\n",
        "        View top element without removing\n",
        "        Time: O(1)\n",
        "        \"\"\"\n",
        "        if self.is_empty():\n",
        "            raise IndexError(\"Peek from empty stack\")\n",
        "        return self.top.data\n",
        "    \n",
        "    def is_empty(self):\n",
        "        \"\"\"Check if stack is empty - Time: O(1)\"\"\"\n",
        "        return self.top is None\n",
        "    \n",
        "    def size(self):\n",
        "        \"\"\"Return size - Time: O(1)\"\"\"\n",
        "        return self._size\n",
        "    \n",
        "    def to_list(self):\n",
        "        \"\"\"Convert to list for visualization (top to bottom)\"\"\"\n",
        "        result = []\n",
        "        current = self.top\n",
        "        while current:\n",
        "            result.append(current.data)\n",
        "            current = current.next\n",
        "        return result[::-1]  # Reverse to show bottom to top\n",
        "\n",
        "# Test LinkedListStack\n",
        "ll_stack = LinkedListStack()\n",
        "\n",
        "print(\"=\" * 50)\n",
        "print(\"Stack with Custom LinkedList\")\n",
        "print(\"=\" * 50)\n",
        "\n",
        "# Push\n",
        "print(\"\\n1. Push Operations:\")\n",
        "for val in [5, 15, 25, 35]:\n",
        "    ll_stack.push(val)\n",
        "    print(f\"   Push {val} → Stack: {ll_stack.to_list()}\")\n",
        "\n",
        "visualize_stack(ll_stack.to_list(), \"LinkedList Stack\")\n",
        "plt.show()\n",
        "\n",
        "# Peek\n",
        "print(f\"\\n2. Peek: Top = {ll_stack.peek()}\")\n",
        "print(f\"   Size: {ll_stack.size()}\")\n",
        "\n",
        "# Pop\n",
        "print(\"\\n3. Pop Operations:\")\n",
        "for _ in range(2):\n",
        "    popped = ll_stack.pop()\n",
        "    print(f\"   Pop → {popped}, Remaining: {ll_stack.to_list()}\")\n",
        "\n",
        "visualize_stack(ll_stack.to_list(), \"After Pops\")\n",
        "plt.show()\n",
        "\n",
        "print(\"\\n\" + \"=\" * 50)\n",
        "print(\"✅ Custom implementation: เข้าใจ internals!\")\n",
        "print(\"=\" * 50)"
    ]
})

# 1.5 Comparison
basics_cells.append({
    "cell_type": "markdown",
    "metadata": {},
    "source": [
        "## 1.5 Comparison: deque vs list vs LinkedList\n",
        "\n",
        "### Performance Comparison\n",
        "\n",
        "| Feature | deque | list | Custom LL |\n",
        "|---------|-------|------|----------|\n",
        "| **Push** | O(1) guaranteed | O(1) amortized | O(1) |\n",
        "| **Pop** | O(1) guaranteed | O(1) | O(1) |\n",
        "| **Peek** | O(1) | O(1) | O(1) |\n",
        "| **Memory** | Efficient | Over-allocation | Node overhead |\n",
        "| **Thread-safe** | ✅ Yes | ❌ No | ❌ No |\n",
        "| **Cache locality** | ✅ Good | ✅ Excellent | ❌ Poor |\n",
        "| **Use case** | **Production** | Simple scripts | Learning |\n",
        "\n",
        "### แนะนำ:\n",
        "\n",
        "1. **✅ Use deque** (Best choice):\n",
        "   ```python\n",
        "   from collections import deque\n",
        "   stack = deque()\n",
        "   ```\n",
        "\n",
        "2. **✅ Use list** (If deque not available):\n",
        "   ```python\n",
        "   stack = []\n",
        "   ```\n",
        "\n",
        "3. **📚 Custom LinkedList** (For learning only):\n",
        "   - เข้าใจ internal working\n",
        "   - ฝึกทักษะ implementation"
    ]
})

basics_cells.append({
    "cell_type": "code",
    "execution_count": None,
    "metadata": {},
    "outputs": [],
    "source": [
        "# Quick comparison table\n",
        "import pandas as pd\n",
        "\n",
        "comparison_data = {\n",
        "    'Operation': ['Push', 'Pop', 'Peek', 'Is Empty', 'Size'],\n",
        "    'deque': ['O(1)', 'O(1)', 'O(1)', 'O(1)', 'O(1)'],\n",
        "    'list': ['O(1)*', 'O(1)', 'O(1)', 'O(1)', 'O(1)'],\n",
        "    'Custom LL': ['O(1)', 'O(1)', 'O(1)', 'O(1)', 'O(1)'],\n",
        "}\n",
        "\n",
        "df = pd.DataFrame(comparison_data)\n",
        "print(\"\\n\" + \"=\" * 60)\n",
        "print(\"Time Complexity Comparison\")\n",
        "print(\"=\" * 60)\n",
        "print(df.to_string(index=False))\n",
        "print(\"\\n* O(1) amortized (occasionally O(n) for resize)\")\n",
        "\n",
        "print(\"\\n\" + \"=\" * 60)\n",
        "print(\"🏆 Winner: collections.deque\")\n",
        "print(\"=\" * 60)\n",
        "print(\"Reasons:\")\n",
        "print(\"✅ Guaranteed O(1) (not amortized)\")\n",
        "print(\"✅ Memory efficient (no over-allocation)\")\n",
        "print(\"✅ Thread-safe operations\")\n",
        "print(\"✅ Designed for stack/queue operations\")"
    ]
})

# 1.6 Practice Exercises
basics_cells.append({
    "cell_type": "markdown",
    "metadata": {},
    "source": [
        "## 1.6 Practice Exercises - Level 1\n",
        "\n",
        "### แบบฝึกหัดพื้นฐาน:\n",
        "\n",
        "**Exercise 1:** Implement `reverse_string()` using stack  \n",
        "Input: `\"HELLO\"`  \n",
        "Output: `\"OLLEH\"`\n",
        "\n",
        "**Exercise 2:** Check if parentheses are balanced  \n",
        "Input: `\"((()))\"` → True  \n",
        "Input: `\"(()\"` → False\n",
        "\n",
        "**Exercise 3:** Implement `min_stack` that returns minimum in O(1)  \n",
        "Push 5, 3, 7, 2 → getMin() should return 2\n",
        "\n",
        "**Exercise 4:** Evaluate postfix expression  \n",
        "Input: `\"23+5*\"` → Output: `25`  \n",
        "(2+3) * 5 = 25\n",
        "\n",
        "---\n",
        "\n",
        "💡 **เฉลยจะอยู่ใน Part 6 (Exercises with Solutions)**"
    ]
})

# Add all cells to notebook
nb['cells'].extend(basics_cells)

# Save
with open('Stack_Tutorial.ipynb', 'w', encoding='utf-8') as f:
    json.dump(nb, f, ensure_ascii=False, indent=1)

print(f"Added {len(basics_cells)} cells for Stack Basics (Part 1)")
print(f"Total cells: {len(nb['cells'])}")
print("\nNext: python add_stack_intermediate.py")
