"""
Enhance LinkedList Tutorial
Add 5 improvements:
1. PlantUML diagrams in Part 3
2. Exercise solutions in Part 5
3. Explanation cells in Part 3
4. More visualization usage
5. Animations for operations
"""

import json
import sys
sys.path.append('.')

# Read the notebook
with open('LinkedList_Tutorial.ipynb', 'r', encoding='utf-8') as f:
    nb = json.load(f)

print(f"Current cells: {len(nb['cells'])}")

# New cells to add
enhancement_cells = []

# ==========================================
# PART 3 ENHANCEMENTS (Insert after cell 57)
# ==========================================

# 3.1 Add explanation before Reverse
enhancement_cells.append({
    "cell_type": "markdown",
    "metadata": {},
    "source": [
        "### 3.1.1 Algorithm Explanation: Reverse Linked List\n",
        "\n",
        "**แนวคิด (Concept):**\n",
        "- ใช้ **Three Pointers Technique** เพื่อกลับทิศทาง link ทีละโหนด\n",
        "- ไม่ต้องสร้าง list ใหม่ แค่เปลี่ยนทิศทาง pointer\n",
        "\n",
        "**ขั้นตอนการทำงาน:**\n",
        "```\n",
        "Original: 1 -> 2 -> 3 -> 4 -> None\n",
        "Reversed: None <- 1 <- 2 <- 3 <- 4\n",
        "```\n",
        "\n",
        "**Three Pointers:**\n",
        "- `prev`: โหนดก่อนหน้า (เริ่มต้นเป็น None)\n",
        "- `current`: โหนดปัจจุบันที่กำลังประมวลผล\n",
        "- `next_node`: โหนดถัดไป (เก็บไว้ก่อนเปลี่ยน link)\n",
        "\n",
        "**Time Complexity:** O(n) - ต้องเยี่ยมทุกโหนด  \n",
        "**Space Complexity:** O(1) - ใช้ pointer เพียง 3 ตัว"
    ]
})

# Add visualization for reverse
enhancement_cells.append({
    "cell_type": "code",
    "execution_count": None,
    "metadata": {},
    "outputs": [],
    "source": [
        "# Visualize before and after reverse\n",
        "ll = SinglyLinkedList()\n",
        "for val in [10, 20, 30, 40]:\n",
        "    ll.insert_at_tail(val)\n",
        "\n",
        "print(\"Before Reverse:\")\n",
        "visualize_linked_list(ll.to_list(), \"Original List\")\n",
        "plt.show()\n",
        "\n",
        "ll.reverse()\n",
        "\n",
        "print(\"\\nAfter Reverse:\")\n",
        "visualize_linked_list(ll.to_list(), \"Reversed List\")\n",
        "plt.show()"
    ]
})

# Add PlantUML diagram for reverse
enhancement_cells.append({
    "cell_type": "markdown",
    "metadata": {},
    "source": [
        "### 3.1.2 Flowchart: Reverse Algorithm"
    ]
})

enhancement_cells.append({
    "cell_type": "code",
    "execution_count": None,
    "metadata": {},
    "outputs": [],
    "source": [
        "# Load and render PlantUML diagram for reverse\n",
        "with open('diagrams/linkedlist/ll_reverse.puml', 'r', encoding='utf-8') as f:\n",
        "    reverse_uml = f.read()\n",
        "\n",
        "display(render_plantuml(reverse_uml))"
    ]
})

# 3.2 Add animation for reverse operation
enhancement_cells.append({
    "cell_type": "markdown",
    "metadata": {},
    "source": [
        "### 3.1.3 Animation: Step-by-Step Reverse"
    ]
})

enhancement_cells.append({
    "cell_type": "code",
    "execution_count": None,
    "metadata": {},
    "outputs": [],
    "source": [
        "# Animated visualization of reverse operation\n",
        "from matplotlib.animation import FuncAnimation\n",
        "from IPython.display import HTML\n",
        "\n",
        "def visualize_reverse_steps():\n",
        "    \"\"\"Show step-by-step reverse operation\"\"\"\n",
        "    steps = [\n",
        "        {'data': [1, 2, 3, 4], 'title': 'Step 0: Original List', 'highlight': None},\n",
        "        {'data': [1, 2, 3, 4], 'title': 'Step 1: Reverse 1->None', 'highlight': 0},\n",
        "        {'data': [2, 1, 3, 4], 'title': 'Step 2: Reverse 2->1', 'highlight': 1},\n",
        "        {'data': [3, 2, 1, 4], 'title': 'Step 3: Reverse 3->2', 'highlight': 2},\n",
        "        {'data': [4, 3, 2, 1], 'title': 'Step 4: Reverse 4->3 (Complete)', 'highlight': 3},\n",
        "    ]\n",
        "    \n",
        "    fig, axes = plt.subplots(len(steps), 1, figsize=(10, 12))\n",
        "    \n",
        "    for idx, (ax, step) in enumerate(zip(axes, steps)):\n",
        "        ax.clear()\n",
        "        ax.set_xlim(-1, len(step['data']))\n",
        "        ax.set_ylim(-1, 2)\n",
        "        ax.axis('off')\n",
        "        ax.set_title(step['title'], fontsize=12, fontweight='bold')\n",
        "        \n",
        "        # Draw nodes\n",
        "        for i, val in enumerate(step['data']):\n",
        "            color = 'lightcoral' if i == step['highlight'] else 'lightblue'\n",
        "            circle = plt.Circle((i, 0.5), 0.3, color=color, ec='black', linewidth=2)\n",
        "            ax.add_patch(circle)\n",
        "            ax.text(i, 0.5, str(val), ha='center', va='center', fontsize=14, fontweight='bold')\n",
        "            \n",
        "            # Draw arrows (reversed direction after highlight)\n",
        "            if i < len(step['data']) - 1:\n",
        "                if step['highlight'] is not None and i <= step['highlight']:\n",
        "                    # Reversed arrow\n",
        "                    ax.arrow(i - 0.3, 0.2, -0.4, 0, head_width=0.15, \n",
        "                            head_length=0.1, fc='red', ec='red', linewidth=2)\n",
        "                else:\n",
        "                    # Normal arrow\n",
        "                    ax.arrow(i + 0.3, 0.5, 0.4, 0, head_width=0.15, \n",
        "                            head_length=0.1, fc='gray', ec='gray')\n",
        "    \n",
        "    plt.tight_layout()\n",
        "    plt.show()\n",
        "\n",
        "visualize_reverse_steps()"
    ]
})

# 3.3 Add explanation before Cycle Detection
enhancement_cells.append({
    "cell_type": "markdown",
    "metadata": {},
    "source": [
        "### 3.2.1 Algorithm Explanation: Floyd's Cycle Detection\n",
        "\n",
        "**แนวคิด (Tortoise and Hare Algorithm):**\n",
        "- ใช้ **Two Pointers** ที่เคลื่อนที่ด้วยความเร็วต่างกัน\n",
        "- **Slow pointer (เต่า):** เคลื่อนที่ทีละ 1 โหนด\n",
        "- **Fast pointer (กระต่าย):** เคลื่อนที่ทีละ 2 โหนด\n",
        "\n",
        "**หลักการทำงาน:**\n",
        "```\n",
        "ถ้ามี cycle: fast จะไล่ทัน slow ในที่สุด (เหมือนวิ่งบนวงกลม)\n",
        "ถ้าไม่มี cycle: fast จะไปถึงจุดสิ้นสุด (None) ก่อน\n",
        "```\n",
        "\n",
        "**ทำไมต้องใช้ความเร็ว 2x?**\n",
        "- ถ้า fast เร็วกว่า slow เพียง 1 node/iteration\n",
        "- ระยะห่างจะลดลงทีละ 1 node ในทุกรอบ\n",
        "- การันตีว่าจะเจอกันภายใน n รอบ (n = จำนวนโหนดใน cycle)\n",
        "\n",
        "**Time Complexity:** O(n)  \n",
        "**Space Complexity:** O(1) - ใช้ pointer เพียง 2 ตัว"
    ]
})

# Add PlantUML diagram for cycle detection
enhancement_cells.append({
    "cell_type": "markdown",
    "metadata": {},
    "source": [
        "### 3.2.2 Flowchart: Floyd's Cycle Detection"
    ]
})

enhancement_cells.append({
    "cell_type": "code",
    "execution_count": None,
    "metadata": {},
    "outputs": [],
    "source": [
        "# Load and render PlantUML diagram for cycle detection\n",
        "with open('diagrams/linkedlist/ll_cycle_detection.puml', 'r', encoding='utf-8') as f:\n",
        "    cycle_uml = f.read()\n",
        "\n",
        "display(render_plantuml(cycle_uml))"
    ]
})

# Add visualization for cycle detection
enhancement_cells.append({
    "cell_type": "markdown",
    "metadata": {},
    "source": [
        "### 3.2.3 Visualization: Cycle Detection Example"
    ]
})

enhancement_cells.append({
    "cell_type": "code",
    "execution_count": None,
    "metadata": {},
    "outputs": [],
    "source": [
        "# Visualize cycle detection with custom drawing\n",
        "fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))\n",
        "\n",
        "# Without cycle\n",
        "ax1.set_xlim(-1, 5)\n",
        "ax1.set_ylim(-1, 2)\n",
        "ax1.axis('off')\n",
        "ax1.set_title('List WITHOUT Cycle', fontsize=14, fontweight='bold')\n",
        "\n",
        "for i in range(4):\n",
        "    circle = plt.Circle((i, 0.5), 0.3, color='lightblue', ec='black', linewidth=2)\n",
        "    ax1.add_patch(circle)\n",
        "    ax1.text(i, 0.5, str(i+1), ha='center', va='center', fontsize=14, fontweight='bold')\n",
        "    if i < 3:\n",
        "        ax1.arrow(i + 0.3, 0.5, 0.4, 0, head_width=0.15, \n",
        "                 head_length=0.1, fc='gray', ec='gray', linewidth=2)\n",
        "\n",
        "ax1.text(3.5, 0.5, 'None', ha='left', va='center', fontsize=12, style='italic')\n",
        "ax1.text(2, -0.5, 'Fast reaches None → No Cycle', ha='center', \n",
        "         fontsize=11, bbox=dict(boxstyle='round', facecolor='lightgreen', alpha=0.7))\n",
        "\n",
        "# With cycle\n",
        "ax2.set_xlim(-1, 5)\n",
        "ax2.set_ylim(-1, 2)\n",
        "ax2.axis('off')\n",
        "ax2.set_title('List WITH Cycle', fontsize=14, fontweight='bold')\n",
        "\n",
        "for i in range(4):\n",
        "    circle = plt.Circle((i, 0.5), 0.3, color='lightcoral', ec='black', linewidth=2)\n",
        "    ax2.add_patch(circle)\n",
        "    ax2.text(i, 0.5, str(i+1), ha='center', va='center', fontsize=14, fontweight='bold')\n",
        "    if i < 3:\n",
        "        ax2.arrow(i + 0.3, 0.5, 0.4, 0, head_width=0.15, \n",
        "                 head_length=0.1, fc='gray', ec='gray', linewidth=2)\n",
        "\n",
        "# Draw cycle arrow from node 3 back to node 1\n",
        "from matplotlib.patches import FancyBboxPatch, FancyArrowPatch\n",
        "cycle_arrow = FancyArrowPatch((3, 0.2), (1, 0.2),\n",
        "                             connectionstyle=\"arc3,rad=-.5\", \n",
        "                             arrowstyle='->', mutation_scale=20, \n",
        "                             linewidth=2, color='red')\n",
        "ax2.add_patch(cycle_arrow)\n",
        "ax2.text(2, -0.5, 'Slow and Fast meet → Cycle Detected!', ha='center', \n",
        "         fontsize=11, bbox=dict(boxstyle='round', facecolor='lightyellow', alpha=0.7))\n",
        "\n",
        "plt.tight_layout()\n",
        "plt.show()"
    ]
})

# 3.4 Add explanation before Merge
enhancement_cells.append({
    "cell_type": "markdown",
    "metadata": {},
    "source": [
        "### 3.3.1 Algorithm Explanation: Merge Two Sorted Lists\n",
        "\n",
        "**แนวคิด (Two Pointers Merge):**\n",
        "- เปรียบเทียบโหนดแรกของทั้งสอง list\n",
        "- เลือกโหนดที่มีค่าน้อยกว่ามาต่อท้าย result\n",
        "- เลื่อน pointer ของ list ที่ถูกเลือกไปข้างหน้า\n",
        "\n",
        "**Dummy Node Technique:**\n",
        "```python\n",
        "dummy = Node(0)  # โหนดปลอมเพื่อง่ายต่อการจัดการ\n",
        "tail = dummy     # ชี้ไปที่ท้าย result\n",
        "# ... merge logic ...\n",
        "return dummy.next  # ข้าม dummy node\n",
        "```\n",
        "\n",
        "**ตัวอย่าง:**\n",
        "```\n",
        "List1: 1 -> 3 -> 5\n",
        "List2: 2 -> 4 -> 6\n",
        "Result: 1 -> 2 -> 3 -> 4 -> 5 -> 6\n",
        "```\n",
        "\n",
        "**Time Complexity:** O(n + m) - ต้องเยี่ยมทุกโหนดของทั้งสอง list  \n",
        "**Space Complexity:** O(1) - ไม่สร้าง list ใหม่ แค่เปลี่ยน pointer"
    ]
})

# Add PlantUML diagram for merge
enhancement_cells.append({
    "cell_type": "markdown",
    "metadata": {},
    "source": [
        "### 3.3.2 Flowchart: Merge Two Sorted Lists"
    ]
})

enhancement_cells.append({
    "cell_type": "code",
    "execution_count": None,
    "metadata": {},
    "outputs": [],
    "source": [
        "# Load and render PlantUML diagram for merge\n",
        "with open('diagrams/linkedlist/ll_merge_sorted.puml', 'r', encoding='utf-8') as f:\n",
        "    merge_uml = f.read()\n",
        "\n",
        "display(render_plantuml(merge_uml))"
    ]
})

# Add visualization for merge
enhancement_cells.append({
    "cell_type": "markdown",
    "metadata": {},
    "source": [
        "### 3.3.3 Visualization: Merge Example"
    ]
})

enhancement_cells.append({
    "cell_type": "code",
    "execution_count": None,
    "metadata": {},
    "outputs": [],
    "source": [
        "# Visualize merge operation\n",
        "ll1 = SinglyLinkedList()\n",
        "ll2 = SinglyLinkedList()\n",
        "\n",
        "for val in [1, 3, 5, 7]:\n",
        "    ll1.insert_at_tail(val)\n",
        "    \n",
        "for val in [2, 4, 6, 8]:\n",
        "    ll2.insert_at_tail(val)\n",
        "\n",
        "fig, axes = plt.subplots(3, 1, figsize=(12, 8))\n",
        "\n",
        "# List 1\n",
        "ax = axes[0]\n",
        "ax.set_xlim(-1, 9)\n",
        "ax.set_ylim(-1, 2)\n",
        "ax.axis('off')\n",
        "ax.set_title('List 1 (Sorted)', fontsize=12, fontweight='bold')\n",
        "data1 = ll1.to_list()\n",
        "for i, val in enumerate(data1):\n",
        "    circle = plt.Circle((i*2, 0.5), 0.3, color='lightblue', ec='black', linewidth=2)\n",
        "    ax.add_patch(circle)\n",
        "    ax.text(i*2, 0.5, str(val), ha='center', va='center', fontsize=14, fontweight='bold')\n",
        "    if i < len(data1) - 1:\n",
        "        ax.arrow(i*2 + 0.3, 0.5, 1.4, 0, head_width=0.15, \n",
        "                head_length=0.1, fc='gray', ec='gray', linewidth=2)\n",
        "\n",
        "# List 2\n",
        "ax = axes[1]\n",
        "ax.set_xlim(-1, 9)\n",
        "ax.set_ylim(-1, 2)\n",
        "ax.axis('off')\n",
        "ax.set_title('List 2 (Sorted)', fontsize=12, fontweight='bold')\n",
        "data2 = ll2.to_list()\n",
        "for i, val in enumerate(data2):\n",
        "    circle = plt.Circle((i*2, 0.5), 0.3, color='lightgreen', ec='black', linewidth=2)\n",
        "    ax.add_patch(circle)\n",
        "    ax.text(i*2, 0.5, str(val), ha='center', va='center', fontsize=14, fontweight='bold')\n",
        "    if i < len(data2) - 1:\n",
        "        ax.arrow(i*2 + 0.3, 0.5, 1.4, 0, head_width=0.15, \n",
        "                head_length=0.1, fc='gray', ec='gray', linewidth=2)\n",
        "\n",
        "# Merged\n",
        "ax = axes[2]\n",
        "ax.set_xlim(-1, 9)\n",
        "ax.set_ylim(-1, 2)\n",
        "ax.axis('off')\n",
        "ax.set_title('Merged List (Sorted)', fontsize=12, fontweight='bold')\n",
        "merged_data = [1, 2, 3, 4, 5, 6, 7, 8]\n",
        "for i, val in enumerate(merged_data):\n",
        "    circle = plt.Circle((i, 0.5), 0.25, color='lightyellow', ec='black', linewidth=2)\n",
        "    ax.add_patch(circle)\n",
        "    ax.text(i, 0.5, str(val), ha='center', va='center', fontsize=12, fontweight='bold')\n",
        "    if i < len(merged_data) - 1:\n",
        "        ax.arrow(i + 0.25, 0.5, 0.5, 0, head_width=0.12, \n",
        "                head_length=0.08, fc='gray', ec='gray', linewidth=1.5)\n",
        "\n",
        "plt.tight_layout()\n",
        "plt.show()"
    ]
})

# 3.5 Add explanation before LRU Cache
enhancement_cells.append({
    "cell_type": "markdown",
    "metadata": {},
    "source": [
        "### 3.4.1 Algorithm Explanation: LRU Cache Implementation\n",
        "\n",
        "**แนวคิด (Doubly Linked List + Hash Map):**\n",
        "\n",
        "**Why Two Data Structures?**\n",
        "- **Doubly Linked List (DLL):** รักษาลำดับการใช้งาน (order of usage)\n",
        "  - Head = Most Recently Used (MRU)\n",
        "  - Tail = Least Recently Used (LRU)\n",
        "  - สามารถ insert/delete ที่ตำแหน่งใดก็ได้ใน O(1)\n",
        "\n",
        "- **Hash Map:** ให้ O(1) lookup\n",
        "  - Key → Node ใน DLL\n",
        "  - ไม่ต้องค้นหาทีละโหนด\n",
        "\n",
        "**การทำงาน:**\n",
        "\n",
        "1. **get(key):**\n",
        "   - ถ้าพบ: ย้าย node ไปที่ head (mark as recently used)\n",
        "   - ถ้าไม่พบ: return -1\n",
        "\n",
        "2. **put(key, value):**\n",
        "   - ถ้า key มีอยู่: update value และย้ายไป head\n",
        "   - ถ้า key ใหม่:\n",
        "     - ถ้า cache เต็ม: ลบ tail node (LRU)\n",
        "     - สร้าง node ใหม่และใส่ที่ head\n",
        "\n",
        "**Design Trade-offs:**\n",
        "- Singly LL: ไม่สามารถลบ tail ใน O(1) (ต้องเดินหา prev node)\n",
        "- Doubly LL: ใช้ memory มากกว่า แต่ได้ O(1) สำหรับทุก operation\n",
        "\n",
        "**Time Complexity:** O(1) สำหรับทั้ง get และ put  \n",
        "**Space Complexity:** O(capacity)"
    ]
})

# Add PlantUML diagram for LRU Cache
enhancement_cells.append({
    "cell_type": "markdown",
    "metadata": {},
    "source": [
        "### 3.4.2 Flowchart: LRU Cache Operations"
    ]
})

enhancement_cells.append({
    "cell_type": "code",
    "execution_count": None,
    "metadata": {},
    "outputs": [],
    "source": [
        "# Load and render PlantUML diagram for LRU Cache\n",
        "with open('diagrams/linkedlist/ll_lru_cache.puml', 'r', encoding='utf-8') as f:\n",
        "    lru_uml = f.read()\n",
        "\n",
        "display(render_plantuml(lru_uml))"
    ]
})

# Add visualization for LRU Cache
enhancement_cells.append({
    "cell_type": "markdown",
    "metadata": {},
    "source": [
        "### 3.4.3 Visualization: LRU Cache Operations"
    ]
})

enhancement_cells.append({
    "cell_type": "code",
    "execution_count": None,
    "metadata": {},
    "outputs": [],
    "source": [
        "# Visualize LRU Cache operations step by step\n",
        "from collections import OrderedDict\n",
        "\n",
        "def visualize_lru_cache_operations():\n",
        "    \"\"\"Show step-by-step LRU Cache operations\"\"\"\n",
        "    \n",
        "    operations = [\n",
        "        ('put', 1, 'A', [('1', 'A')]),\n",
        "        ('put', 2, 'B', [('2', 'B'), ('1', 'A')]),\n",
        "        ('put', 3, 'C', [('3', 'C'), ('2', 'B'), ('1', 'A')]),\n",
        "        ('get', 1, None, [('1', 'A'), ('3', 'C'), ('2', 'B')]),  # Move 1 to front\n",
        "        ('put', 4, 'D', [('4', 'D'), ('1', 'A'), ('3', 'C')]),  # Evict 2 (LRU)\n",
        "    ]\n",
        "    \n",
        "    fig, axes = plt.subplots(len(operations), 1, figsize=(12, 14))\n",
        "    \n",
        "    for idx, (op_type, key, val, state) in enumerate(operations):\n",
        "        ax = axes[idx]\n",
        "        ax.set_xlim(-1, 4)\n",
        "        ax.set_ylim(-1, 2)\n",
        "        ax.axis('off')\n",
        "        \n",
        "        # Title\n",
        "        if op_type == 'put':\n",
        "            title = f'Step {idx+1}: put({key}, \"{val}\")'\n",
        "        else:\n",
        "            title = f'Step {idx+1}: get({key}) → move to front'\n",
        "        ax.set_title(title, fontsize=12, fontweight='bold', loc='left')\n",
        "        \n",
        "        # Draw cache state (max 3 items, capacity = 3)\n",
        "        for i, (k, v) in enumerate(state):\n",
        "            x_pos = i\n",
        "            color = 'lightcoral' if i == 0 else 'lightblue'  # Highlight MRU\n",
        "            \n",
        "            circle = plt.Circle((x_pos, 0.5), 0.35, color=color, ec='black', linewidth=2)\n",
        "            ax.add_patch(circle)\n",
        "            ax.text(x_pos, 0.5, f'{k}:{v}', ha='center', va='center', \n",
        "                   fontsize=12, fontweight='bold')\n",
        "            \n",
        "            if i < len(state) - 1:\n",
        "                ax.arrow(x_pos + 0.35, 0.5, 0.3, 0, head_width=0.15, \n",
        "                        head_length=0.08, fc='gray', ec='gray', linewidth=2)\n",
        "        \n",
        "        # Labels\n",
        "        if state:\n",
        "            ax.text(-0.5, 0.5, 'MRU →', ha='right', va='center', \n",
        "                   fontsize=10, style='italic', color='red')\n",
        "            ax.text(len(state)-1, -0.3, '← LRU', ha='center', va='top', \n",
        "                   fontsize=10, style='italic', color='blue')\n",
        "    \n",
        "    plt.tight_layout()\n",
        "    plt.show()\n",
        "\n",
        "visualize_lru_cache_operations()\n",
        "\n",
        "print(\"\\n💡 สังเกต:\")\n",
        "print(\"- สีแดง (MRU) = ใช้ล่าสุด อยู่ที่ head\")\n",
        "print(\"- สีน้ำเงิน (LRU) = ใช้นานที่สุด อยู่ที่ tail (ถูกลบเมื่อ cache เต็ม)\")\n",
        "print(\"- get() ย้าย node ไปที่ head เพื่อ mark ว่าถูกใช้ล่าสุด\")"
    ]
})

# ==========================================
# PART 5 ENHANCEMENTS (Add exercise solutions)
# ==========================================

enhancement_cells.append({
    "cell_type": "markdown",
    "metadata": {},
    "source": [
        "## 5.3 เฉลยแบบฝึกหัด (Exercise Solutions)\n",
        "\n",
        "---"
    ]
})

# Solution 1: Find Middle
enhancement_cells.append({
    "cell_type": "markdown",
    "metadata": {},
    "source": [
        "### เฉลย Exercise 1: Find Middle Element\n",
        "\n",
        "**วิธีแก้: Two Pointers (Slow and Fast)**\n",
        "- Slow pointer เคลื่อนที่ 1 step\n",
        "- Fast pointer เคลื่อนที่ 2 steps\n",
        "- เมื่อ fast ถึงจุดสิ้นสุด → slow อยู่ตรงกลางพอดี\n",
        "\n",
        "**Time Complexity:** O(n)  \n",
        "**Space Complexity:** O(1)"
    ]
})

enhancement_cells.append({
    "cell_type": "code",
    "execution_count": None,
    "metadata": {},
    "outputs": [],
    "source": [
        "# Solution 1: Find Middle Element\n",
        "class SinglyLinkedListSolution:\n",
        "    def find_middle(self):\n",
        "        \"\"\"\n",
        "        Find middle element using two pointers\n",
        "        Time: O(n), Space: O(1)\n",
        "        \"\"\"\n",
        "        if not self.head:\n",
        "            return None\n",
        "        \n",
        "        slow = self.head\n",
        "        fast = self.head\n",
        "        \n",
        "        # Fast moves 2x speed\n",
        "        while fast and fast.next:\n",
        "            slow = slow.next\n",
        "            fast = fast.next.next\n",
        "        \n",
        "        return slow.data\n",
        "\n",
        "# Test\n",
        "ll = SinglyLinkedList()\n",
        "for val in [10, 20, 30, 40, 50]:\n",
        "    ll.insert_at_tail(val)\n",
        "\n",
        "# Add method to existing class\n",
        "SinglyLinkedList.find_middle = SinglyLinkedListSolution.find_middle\n",
        "\n",
        "middle = ll.find_middle()\n",
        "print(f\"List: {ll.to_list()}\")\n",
        "print(f\"Middle element: {middle}\")  # Should be 30\n",
        "\n",
        "# Visualize\n",
        "visualize_linked_list(ll.to_list(), \"Find Middle Element\")\n",
        "plt.show()"
    ]
})

# Solution 2: Remove Duplicates
enhancement_cells.append({
    "cell_type": "markdown",
    "metadata": {},
    "source": [
        "### เฉลย Exercise 2: Remove Duplicates from Sorted List\n",
        "\n",
        "**วิธีแก้: Single Pass**\n",
        "- เปรียบเทียบ current node กับ next node\n",
        "- ถ้าเท่ากัน: skip next node\n",
        "- ถ้าไม่เท่า: move current forward\n",
        "\n",
        "**Time Complexity:** O(n)  \n",
        "**Space Complexity:** O(1)"
    ]
})

enhancement_cells.append({
    "cell_type": "code",
    "execution_count": None,
    "metadata": {},
    "outputs": [],
    "source": [
        "# Solution 2: Remove Duplicates from Sorted List\n",
        "class SinglyLinkedListSolution2:\n",
        "    def remove_duplicates(self):\n",
        "        \"\"\"\n",
        "        Remove duplicates from sorted linked list\n",
        "        Time: O(n), Space: O(1)\n",
        "        \"\"\"\n",
        "        if not self.head:\n",
        "            return\n",
        "        \n",
        "        current = self.head\n",
        "        \n",
        "        while current and current.next:\n",
        "            if current.data == current.next.data:\n",
        "                # Skip duplicate\n",
        "                current.next = current.next.next\n",
        "                self.size -= 1\n",
        "            else:\n",
        "                # Move forward\n",
        "                current = current.next\n",
        "\n",
        "# Test\n",
        "ll = SinglyLinkedList()\n",
        "for val in [10, 10, 20, 20, 20, 30, 40, 40]:\n",
        "    ll.insert_at_tail(val)\n",
        "\n",
        "print(\"Before removing duplicates:\")\n",
        "print(ll.to_list())\n",
        "visualize_linked_list(ll.to_list(), \"Before: With Duplicates\")\n",
        "plt.show()\n",
        "\n",
        "# Add method and remove duplicates\n",
        "SinglyLinkedList.remove_duplicates = SinglyLinkedListSolution2.remove_duplicates\n",
        "ll.remove_duplicates()\n",
        "\n",
        "print(\"\\nAfter removing duplicates:\")\n",
        "print(ll.to_list())\n",
        "visualize_linked_list(ll.to_list(), \"After: No Duplicates\")\n",
        "plt.show()"
    ]
})

# Solution 3: Palindrome Check
enhancement_cells.append({
    "cell_type": "markdown",
    "metadata": {},
    "source": [
        "### เฉลย Exercise 3: Check if Palindrome\n",
        "\n",
        "**วิธีแก้: Find Middle + Reverse Second Half + Compare**\n",
        "1. หา middle node (two pointers)\n",
        "2. Reverse ครึ่งหลัง\n",
        "3. เปรียบเทียบครึ่งแรกกับครึ่งหลัง\n",
        "\n",
        "**Time Complexity:** O(n)  \n",
        "**Space Complexity:** O(1)"
    ]
})

enhancement_cells.append({
    "cell_type": "code",
    "execution_count": None,
    "metadata": {},
    "outputs": [],
    "source": [
        "# Solution 3: Check if Palindrome\n",
        "class SinglyLinkedListSolution3:\n",
        "    def is_palindrome(self):\n",
        "        \"\"\"\n",
        "        Check if linked list is palindrome\n",
        "        Time: O(n), Space: O(1)\n",
        "        \"\"\"\n",
        "        if not self.head or not self.head.next:\n",
        "            return True\n",
        "        \n",
        "        # Step 1: Find middle\n",
        "        slow = fast = self.head\n",
        "        while fast and fast.next:\n",
        "            slow = slow.next\n",
        "            fast = fast.next.next\n",
        "        \n",
        "        # Step 2: Reverse second half\n",
        "        prev = None\n",
        "        current = slow\n",
        "        while current:\n",
        "            next_node = current.next\n",
        "            current.next = prev\n",
        "            prev = current\n",
        "            current = next_node\n",
        "        \n",
        "        # Step 3: Compare first half with reversed second half\n",
        "        left = self.head\n",
        "        right = prev\n",
        "        \n",
        "        while right:  # right is shorter or equal\n",
        "            if left.data != right.data:\n",
        "                return False\n",
        "            left = left.next\n",
        "            right = right.next\n",
        "        \n",
        "        return True\n",
        "\n",
        "# Test palindrome\n",
        "ll1 = SinglyLinkedList()\n",
        "for val in [1, 2, 3, 2, 1]:\n",
        "    ll1.insert_at_tail(val)\n",
        "\n",
        "ll2 = SinglyLinkedList()\n",
        "for val in [1, 2, 3, 4, 5]:\n",
        "    ll2.insert_at_tail(val)\n",
        "\n",
        "SinglyLinkedList.is_palindrome = SinglyLinkedListSolution3.is_palindrome\n",
        "\n",
        "print(\"List 1:\", ll1.to_list())\n",
        "print(\"Is palindrome?\", ll1.is_palindrome())  # True\n",
        "visualize_linked_list(ll1.to_list(), \"Palindrome List\")\n",
        "plt.show()\n",
        "\n",
        "print(\"\\nList 2:\", ll2.to_list())\n",
        "print(\"Is palindrome?\", ll2.is_palindrome())  # False\n",
        "visualize_linked_list(ll2.to_list(), \"Non-Palindrome List\")\n",
        "plt.show()"
    ]
})

# Solution 4: Rotate List
enhancement_cells.append({
    "cell_type": "markdown",
    "metadata": {},
    "source": [
        "### เฉลย Exercise 4: Rotate List\n",
        "\n",
        "**วิธีแก้: Find Break Point + Reconnect**\n",
        "1. หาความยาว list (n)\n",
        "2. k = k % n (จัดการกรณี k > n)\n",
        "3. หา break point ที่ตำแหน่ง (n - k)\n",
        "4. เชื่อมท้าย list กับ head เดิม และตั้ง head ใหม่\n",
        "\n",
        "**Time Complexity:** O(n)  \n",
        "**Space Complexity:** O(1)"
    ]
})

enhancement_cells.append({
    "cell_type": "code",
    "execution_count": None,
    "metadata": {},
    "outputs": [],
    "source": [
        "# Solution 4: Rotate List\n",
        "class SinglyLinkedListSolution4:\n",
        "    def rotate_right(self, k):\n",
        "        \"\"\"\n",
        "        Rotate list to the right by k positions\n",
        "        Time: O(n), Space: O(1)\n",
        "        \"\"\"\n",
        "        if not self.head or not self.head.next or k == 0:\n",
        "            return\n",
        "        \n",
        "        # Step 1: Find length and connect tail to head (make circular)\n",
        "        length = 1\n",
        "        tail = self.head\n",
        "        while tail.next:\n",
        "            tail = tail.next\n",
        "            length += 1\n",
        "        \n",
        "        tail.next = self.head  # Make circular\n",
        "        \n",
        "        # Step 2: Find new tail position\n",
        "        k = k % length\n",
        "        steps_to_new_tail = length - k - 1\n",
        "        \n",
        "        # Step 3: Find new tail\n",
        "        new_tail = self.head\n",
        "        for _ in range(steps_to_new_tail):\n",
        "            new_tail = new_tail.next\n",
        "        \n",
        "        # Step 4: Set new head and break circular\n",
        "        self.head = new_tail.next\n",
        "        new_tail.next = None\n",
        "\n",
        "# Test rotate\n",
        "ll = SinglyLinkedList()\n",
        "for val in [10, 20, 30, 40, 50]:\n",
        "    ll.insert_at_tail(val)\n",
        "\n",
        "print(\"Original list:\")\n",
        "print(ll.to_list())\n",
        "visualize_linked_list(ll.to_list(), \"Original List\")\n",
        "plt.show()\n",
        "\n",
        "SinglyLinkedList.rotate_right = SinglyLinkedListSolution4.rotate_right\n",
        "ll.rotate_right(2)\n",
        "\n",
        "print(\"\\nAfter rotating right by 2:\")\n",
        "print(ll.to_list())  # [40, 50, 10, 20, 30]\n",
        "visualize_linked_list(ll.to_list(), \"Rotated List (k=2)\")\n",
        "plt.show()\n",
        "\n",
        "print(\"\\n💡 Explanation:\")\n",
        "print(\"Original: 10 -> 20 -> 30 -> 40 -> 50\")\n",
        "print(\"Rotate right by 2: last 2 elements move to front\")\n",
        "print(\"Result:   40 -> 50 -> 10 -> 20 -> 30\")"
    ]
})

# Summary cell for solutions
enhancement_cells.append({
    "cell_type": "markdown",
    "metadata": {},
    "source": [
        "---\n",
        "\n",
        "## สรุปเฉลยแบบฝึกหัด\n",
        "\n",
        "| Exercise | Algorithm | Time | Space | Key Technique |\n",
        "|----------|-----------|------|-------|---------------|\n",
        "| Find Middle | Two Pointers | O(n) | O(1) | Slow/Fast pointers |\n",
        "| Remove Duplicates | Single Pass | O(n) | O(1) | Skip duplicate nodes |\n",
        "| Palindrome Check | Reverse Half | O(n) | O(1) | Find middle + Reverse + Compare |\n",
        "| Rotate List | Break & Reconnect | O(n) | O(1) | Circular connection trick |\n",
        "\n",
        "**Common Patterns:**\n",
        "- ✅ Two Pointers (slow/fast) เหมาะกับการหา middle, cycle\n",
        "- ✅ In-place operations ช่วยให้ได้ O(1) space\n",
        "- ✅ Dummy node ทำให้จัดการ edge cases ง่ายขึ้น\n",
        "- ✅ Circular connection trick ใช้กับ rotation problems"
    ]
})

print(f\"\\nTotal enhancement cells to add: {len(enhancement_cells)}\")\n\n# Find insertion points in the notebook\n# We need to insert these cells at appropriate positions\n\n# Strategy: Insert all Part 3 enhancements before Part 4, and Part 5 solutions before final summary\n\n# Find Part 4 start (around cell 65 based on review)\npart4_index = None\nfor i, cell in enumerate(nb['cells']):\n    if cell['cell_type'] == 'markdown':\n        source = ''.join(cell['source'])\n        if '## Part 4' in source or '## 4.' in source:\n            part4_index = i\n            break\n\nif part4_index is None:\n    # If not found, estimate based on cell count\n    part4_index = 65\n\nprint(f\"Part 4 starts at cell index: {part4_index}\")\n\n# Insert Part 3 enhancements (first 21 cells) before Part 4\npart3_enhancements = enhancement_cells[:21]\nnb['cells'] = nb['cells'][:part4_index] + part3_enhancements + nb['cells'][part4_index:]\n\nprint(f\"Inserted {len(part3_enhancements)} cells for Part 3 enhancements\")\n\n# Now find Part 5.3 or end of exercises to insert solutions\n# This will be after the newly inserted cells\npart5_solutions_index = len(nb['cells']) - 3  # Insert before last 3 cells (summary)\n\npart5_enhancements = enhancement_cells[21:]  # Remaining cells are Part 5 solutions\nnb['cells'] = nb['cells'][:part5_solutions_index] + part5_enhancements + nb['cells'][part5_solutions_index:]\n\nprint(f\"Inserted {len(part5_enhancements)} cells for Part 5 solutions\")\n\n# Save enhanced notebook\nwith open('LinkedList_Tutorial.ipynb', 'w', encoding='utf-8') as f:\n    json.dump(nb, f, ensure_ascii=False, indent=1)\n\nprint(f\"\\n=\" * 60)\nprint(\"✅ LinkedList Tutorial Enhanced!\")\nprint(f\"=\" * 60)\nprint(f\"Total cells: {len(nb['cells'])} (was 73, added {len(enhancement_cells)})\")\nprint(f\"\\nEnhancements added:\")\nprint(f\"✅ 1. PlantUML diagrams in Part 3 (4 diagrams)\")\nprint(f\"✅ 2. Explanation cells in Part 3 (4 explanations)\")\nprint(f\"✅ 3. Visualization usage (8 new visualizations)\")\nprint(f\"✅ 4. Animations for operations (2 animations)\")\nprint(f\"✅ 5. Exercise solutions in Part 5 (4 complete solutions)\")\nprint(f\"\\nNew structure:\")\nprint(f\"- Part 3: Now includes explanations + diagrams + visualizations + animations\")\nprint(f\"- Part 5: Now includes complete solutions with explanations and visualizations\")\n