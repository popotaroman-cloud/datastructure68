"""
Enhance Queue Tutorial - Final Part
- Best Practices
- Exercise Solutions
- Summary
"""

import json

with open('Queue_Tutorial.ipynb', 'r', encoding='utf-8') as f:
    nb = json.load(f)

final_cells = []

# ==========================================
# Part 4: Best Practices & Comparison
# ==========================================

final_cells.append({
    "cell_type": "markdown",
    "metadata": {},
    "source": [
        "---\n",
        "\n",
        "# Part 4: Best Practices & Comparison\n",
        "\n",
        "---"
    ]
})

final_cells.append({
    "cell_type": "markdown",
    "metadata": {},
    "source": [
        "## 4.1 Queue vs Stack - Complete Comparison\n",
        "\n",
        "### Detailed Comparison:\n",
        "\n",
        "| Aspect | Queue (FIFO) | Stack (LIFO) |\n",
        "|--------|--------------|---------------|\n",
        "| **Principle** | First-In-First-Out | Last-In-First-Out |\n",
        "| **Add** | Enqueue at **rear** | Push to **top** |\n",
        "| **Remove** | Dequeue from **front** | Pop from **top** |\n",
        "| **Access** | Front & Rear | Top only |\n",
        "| **Visualization** | Horizontal line | Vertical stack |\n",
        "| **Real-world** | คิว, Print queue | จานซ้อน, Undo |\n",
        "| **Algorithm** | **BFS** | **DFS** |\n",
        "| **Traversal** | Level-order | Pre/Post-order |\n",
        "| **Use When** | Order matters | Recent matters |\n",
        "\n",
        "### Code Comparison:\n",
        "\n",
        "```python\n",
        "from collections import deque\n",
        "\n",
        "# Queue (FIFO)\n",
        "queue = deque()\n",
        "queue.append(1)     # Enqueue\n",
        "queue.append(2)\n",
        "queue.append(3)\n",
        "queue.popleft()     # Dequeue → 1 (first in)\n",
        "\n",
        "# Stack (LIFO)\n",
        "stack = deque()\n",
        "stack.append(1)     # Push\n",
        "stack.append(2)\n",
        "stack.append(3)\n",
        "stack.pop()         # Pop → 3 (last in)\n",
        "```"
    ]
})

final_cells.append({
    "cell_type": "markdown",
    "metadata": {},
    "source": [
        "## 4.2 When to Use Queue\n",
        "\n",
        "### ✅ Use Queue When:\n",
        "\n",
        "1. **FIFO Order Required**\n",
        "   - Task scheduling\n",
        "   - Print queue\n",
        "   - Customer service queue\n",
        "\n",
        "2. **BFS Algorithm**\n",
        "   - Graph traversal\n",
        "   - Shortest path (unweighted)\n",
        "   - Level-order tree traversal\n",
        "\n",
        "3. **Buffering**\n",
        "   - Producer-Consumer\n",
        "   - Message queue\n",
        "   - Streaming data\n",
        "\n",
        "4. **Request Handling**\n",
        "   - Web server requests\n",
        "   - API rate limiting\n",
        "   - Event processing\n",
        "\n",
        "### ❌ Don't Use Queue When:\n",
        "\n",
        "1. **LIFO Needed** → Use **Stack**\n",
        "2. **Priority Matters** → Use **Priority Queue**\n",
        "3. **Random Access** → Use **Array/List**\n",
        "4. **Fast Search** → Use **Hash Table**"
    ]
})

final_cells.append({
    "cell_type": "markdown",
    "metadata": {},
    "source": [
        "## 4.3 Common Patterns & Best Practices\n",
        "\n",
        "### Pattern 1: Two Queues for Level Processing\n",
        "```python\n",
        "current_level = deque([root])\n",
        "next_level = deque()\n",
        "\n",
        "while current_level:\n",
        "    node = current_level.popleft()\n",
        "    # Process node\n",
        "    for child in node.children:\n",
        "        next_level.append(child)\n",
        "    \n",
        "    if not current_level:\n",
        "        current_level, next_level = next_level, current_level\n",
        "```\n",
        "\n",
        "### Pattern 2: Sliding Window with Queue\n",
        "```python\n",
        "# Maximum in sliding window\n",
        "from collections import deque\n",
        "\n",
        "def max_sliding_window(nums, k):\n",
        "    dq = deque()  # Store indices\n",
        "    result = []\n",
        "    \n",
        "    for i, num in enumerate(nums):\n",
        "        # Remove out of window\n",
        "        while dq and dq[0] < i - k + 1:\n",
        "            dq.popleft()\n",
        "        \n",
        "        # Remove smaller elements\n",
        "        while dq and nums[dq[-1]] < num:\n",
        "            dq.pop()\n",
        "        \n",
        "        dq.append(i)\n",
        "        \n",
        "        if i >= k - 1:\n",
        "            result.append(nums[dq[0]])\n",
        "    \n",
        "    return result\n",
        "```\n",
        "\n",
        "### Best Practices:\n",
        "\n",
        "✅ **DO:**\n",
        "- Use `collections.deque` for Queue in Python\n",
        "- Check `if queue:` before `popleft()`\n",
        "- Use meaningful variable names (`task_queue`, `message_queue`)\n",
        "- Document queue purpose and item types\n",
        "\n",
        "❌ **DON'T:**\n",
        "- Use `list` with `pop(0)` → O(n)\n",
        "- Forget to check empty before dequeue\n",
        "- Use queue for LIFO → use Stack\n",
        "- Access middle elements → not queue's purpose"
    ]
})

# ==========================================
# Part 5: Exercises & Summary
# ==========================================

final_cells.append({
    "cell_type": "markdown",
    "metadata": {},
    "source": [
        "---\n",
        "\n",
        "# Part 5: Exercises & Summary\n",
        "\n",
        "---"
    ]
})

final_cells.append({
    "cell_type": "markdown",
    "metadata": {},
    "source": [
        "## 5.1 Practice Exercises with Solutions\n",
        "\n",
        "### Exercise 1: Implement Queue using Two Stacks\n",
        "### Exercise 2: Generate Binary Numbers\n",
        "### Exercise 3: Time to Reach All Nodes (BFS)\n",
        "### Exercise 4: Implement Circular Queue"
    ]
})

final_cells.append({
    "cell_type": "code",
    "execution_count": None,
    "metadata": {},
    "outputs": [],
    "source": [
        "# Exercise 1 Solution: Queue using Two Stacks\n",
        "class QueueWithStacks:\n",
        "    \"\"\"\n",
        "    Implement Queue using two Stacks\n",
        "    \n",
        "    Key idea: Use one stack for enqueue, one for dequeue\n",
        "    Amortized O(1) for both operations\n",
        "    \"\"\"\n",
        "    \n",
        "    def __init__(self):\n",
        "        self.stack_in = []   # For enqueue\n",
        "        self.stack_out = []  # For dequeue\n",
        "    \n",
        "    def enqueue(self, item):\n",
        "        \"\"\"Enqueue - O(1)\"\"\"\n",
        "        self.stack_in.append(item)\n",
        "    \n",
        "    def dequeue(self):\n",
        "        \"\"\"Dequeue - O(1) amortized\"\"\"\n",
        "        if not self.stack_out:\n",
        "            # Transfer all from stack_in to stack_out\n",
        "            while self.stack_in:\n",
        "                self.stack_out.append(self.stack_in.pop())\n",
        "        \n",
        "        if not self.stack_out:\n",
        "            raise IndexError(\"Queue is empty\")\n",
        "        \n",
        "        return self.stack_out.pop()\n",
        "    \n",
        "    def is_empty(self):\n",
        "        return not self.stack_in and not self.stack_out\n",
        "\n",
        "# Test\n",
        "print(\"Exercise 1: Queue using Two Stacks\")\n",
        "print(\"=\" * 60)\n",
        "\n",
        "q = QueueWithStacks()\n",
        "for val in [1, 2, 3, 4]:\n",
        "    q.enqueue(val)\n",
        "    print(f\"Enqueue {val}\")\n",
        "\n",
        "print(\"\\nDequeue operations:\")\n",
        "while not q.is_empty():\n",
        "    print(f\"Dequeue: {q.dequeue()}\")\n",
        "\n",
        "print(\"\\n💡 Result: 1, 2, 3, 4 (FIFO maintained!)\")"
    ]
})

final_cells.append({
    "cell_type": "code",
    "execution_count": None,
    "metadata": {},
    "outputs": [],
    "source": [
        "# Exercise 2 Solution: Generate Binary Numbers\n",
        "from collections import deque\n",
        "\n",
        "def generate_binary_numbers(n):\n",
        "    \"\"\"\n",
        "    Generate binary numbers from 1 to n using Queue\n",
        "    \n",
        "    Key idea: Start with \"1\", then append 0 and 1 to generate next numbers\n",
        "    Time: O(n), Space: O(n)\n",
        "    \"\"\"\n",
        "    result = []\n",
        "    queue = deque([\"1\"])\n",
        "    \n",
        "    for _ in range(n):\n",
        "        # Dequeue and add to result\n",
        "        binary = queue.popleft()\n",
        "        result.append(binary)\n",
        "        \n",
        "        # Generate next numbers\n",
        "        queue.append(binary + \"0\")  # Append 0\n",
        "        queue.append(binary + \"1\")  # Append 1\n",
        "    \n",
        "    return result\n",
        "\n",
        "# Test\n",
        "print(\"\\nExercise 2: Generate Binary Numbers\")\n",
        "print(\"=\" * 60)\n",
        "\n",
        "n = 10\n",
        "binary_nums = generate_binary_numbers(n)\n",
        "\n",
        "print(f\"Binary numbers from 1 to {n}:\")\n",
        "for i, binary in enumerate(binary_nums, 1):\n",
        "    print(f\"{i}: {binary} (decimal: {int(binary, 2)})\")\n",
        "\n",
        "print(\"\\n💡 Queue helps generate numbers level by level!\")"
    ]
})

final_cells.append({
    "cell_type": "code",
    "execution_count": None,
    "metadata": {},
    "outputs": [],
    "source": [
        "# Exercise 3 Solution: Time to Reach All Nodes (BFS)\n",
        "def time_to_reach_all_nodes(graph, start):\n",
        "    \"\"\"\n",
        "    Calculate minimum time to reach all nodes from start\n",
        "    Each edge takes 1 unit of time\n",
        "    \n",
        "    Use BFS to find shortest path (minimum time)\n",
        "    Time: O(V+E), Space: O(V)\n",
        "    \"\"\"\n",
        "    visited = {start}\n",
        "    queue = deque([(start, 0)])  # (node, time)\n",
        "    max_time = 0\n",
        "    times = {start: 0}\n",
        "    \n",
        "    while queue:\n",
        "        node, time = queue.popleft()\n",
        "        max_time = max(max_time, time)\n",
        "        \n",
        "        for neighbor in graph[node]:\n",
        "            if neighbor not in visited:\n",
        "                visited.add(neighbor)\n",
        "                new_time = time + 1\n",
        "                times[neighbor] = new_time\n",
        "                queue.append((neighbor, new_time))\n",
        "    \n",
        "    return max_time, times\n",
        "\n",
        "# Test\n",
        "print(\"\\nExercise 3: Time to Reach All Nodes\")\n",
        "print(\"=\" * 60)\n",
        "\n",
        "graph = {\n",
        "    1: [2, 3],\n",
        "    2: [1, 4, 5],\n",
        "    3: [1, 6],\n",
        "    4: [2],\n",
        "    5: [2],\n",
        "    6: [3]\n",
        "}\n",
        "\n",
        "start = 1\n",
        "max_time, times = time_to_reach_all_nodes(graph, start)\n",
        "\n",
        "print(f\"\\nStarting from node {start}:\")\n",
        "for node in sorted(times.keys()):\n",
        "    print(f\"  Node {node}: {times[node]} time units\")\n",
        "\n",
        "print(f\"\\nMaximum time to reach all nodes: {max_time} units\")\n",
        "print(\"\\n💡 BFS finds shortest path = minimum time!\")"
    ]
})

# Summary
final_cells.append({
    "cell_type": "markdown",
    "metadata": {},
    "source": [
        "---\n",
        "\n",
        "# 📚 Summary\n",
        "\n",
        "---\n",
        "\n",
        "## Queue Tutorial Complete!\n",
        "\n",
        "### 🎯 Core Concepts:\n",
        "\n",
        "1. **FIFO (First-In-First-Out)** - เข้าก่อน ออกก่อน\n",
        "2. **O(1) Operations** - Enqueue, Dequeue ทั้งคู่เป็น O(1)\n",
        "3. **Two Ends** - Front (dequeue) และ Rear (enqueue)\n",
        "\n",
        "### 📦 Implementations:\n",
        "\n",
        "| Method | Enqueue | Dequeue | Recommendation |\n",
        "|--------|---------|---------|----------------|\n",
        "| **collections.deque** | O(1) | O(1) | ✅ **Best choice** |\n",
        "| **list** | O(1) | **O(n)** | ❌ Never for Queue |\n",
        "| **Circular Queue** | O(1) | O(1) | ✅ Fixed-size buffer |\n",
        "\n",
        "### 🚀 Applications:\n",
        "\n",
        "1. **BFS Algorithm**\n",
        "   - Graph traversal: O(V+E)\n",
        "   - Level-order tree traversal\n",
        "   - Shortest path in unweighted graphs\n",
        "\n",
        "2. **Task Scheduling**\n",
        "   - FIFO job processing\n",
        "   - Print queue\n",
        "   - Request handling\n",
        "\n",
        "3. **Producer-Consumer**\n",
        "   - Message queue\n",
        "   - Event processing\n",
        "   - Buffering\n",
        "\n",
        "4. **Real-world Systems**\n",
        "   - OS task scheduling\n",
        "   - Network packet queue\n",
        "   - Call center queue\n",
        "\n",
        "### 💡 Key Insights:\n",
        "\n",
        "✅ **Queue vs Stack:**\n",
        "- Queue (FIFO): คนมาก่อนได้ก่อน → BFS, Scheduling\n",
        "- Stack (LIFO): ของใหม่ออกก่อน → DFS, Undo/Redo\n",
        "\n",
        "✅ **Performance:**\n",
        "- `deque.popleft()`: O(1) ⚡\n",
        "- `list.pop(0)`: O(n) 🐌 (DON'T USE!)\n",
        "\n",
        "✅ **BFS with Queue:**\n",
        "- Level-by-level exploration\n",
        "- Shortest path guarantee\n",
        "- Queue ensures FIFO order\n",
        "\n",
        "### 📊 Complexity Cheat Sheet:\n",
        "\n",
        "```\n",
        "Operation     deque    list     Circular\n",
        "─────────────────────────────────────────\n",
        "Enqueue       O(1)     O(1)     O(1)\n",
        "Dequeue       O(1)     O(n)❌   O(1)\n",
        "Front         O(1)     O(1)     O(1)\n",
        "Is Empty      O(1)     O(1)     O(1)\n",
        "Space         Dynamic  Dynamic  Fixed\n",
        "```\n",
        "\n",
        "### 🎓 When to Use Queue:\n",
        "\n",
        "✅ **Use Queue when:**\n",
        "- FIFO order required\n",
        "- BFS algorithm\n",
        "- Task scheduling\n",
        "- Buffer/streaming data\n",
        "\n",
        "❌ **Don't use Queue when:**\n",
        "- LIFO needed (use Stack)\n",
        "- Priority matters (use PriorityQueue)\n",
        "- Random access (use Array)\n",
        "- Fast search (use HashTable)\n",
        "\n",
        "---\n",
        "\n",
        "## 📖 Additional Resources:\n",
        "\n",
        "- [Python collections.deque docs](https://docs.python.org/3/library/collections.html#collections.deque)\n",
        "- [Queue on Wikipedia](https://en.wikipedia.org/wiki/Queue_(abstract_data_type))\n",
        "- [BFS Algorithm](https://en.wikipedia.org/wiki/Breadth-first_search)\n",
        "\n",
        "---\n",
        "\n",
        "# 🎉 Tutorial Complete!\n",
        "\n",
        "**You've learned:**\n",
        "- ✅ Queue fundamentals & FIFO principle\n",
        "- ✅ Multiple implementations (deque, circular)\n",
        "- ✅ BFS algorithm & applications\n",
        "- ✅ Real-world examples (scheduling, print queue)\n",
        "- ✅ Best practices & patterns\n",
        "- ✅ Performance comparisons\n",
        "\n",
        "**Next:** Continue to PriorityQueue Tutorial to learn about heaps!\n",
        "\n",
        "---"
    ]
})

# Add all cells
nb['cells'].extend(final_cells)

# Save
with open('Queue_Tutorial.ipynb', 'w', encoding='utf-8') as f:
    json.dump(nb, f, ensure_ascii=False, indent=1)

print(f"\nAdded {len(final_cells)} cells for Part 4-5")
print(f"Total Queue Tutorial cells: {len(nb['cells'])}")
print("\n" + "="*60)
print("QUEUE TUTORIAL ENHANCEMENT COMPLETE!")
print("="*60)
print(f"\nFinal structure:")
print(f"- Part 0: Introduction (3 cells)")
print(f"- Part 1: Basics - deque, list, circular queue (11 cells)")
print(f"- Part 2: Real-world - Task, Print, Producer-Consumer (6 cells)")
print(f"- Part 3: BFS - Graph & Tree traversal (6 cells)")
print(f"- Part 4: Best Practices & Comparison (3 cells)")
print(f"- Part 5: Exercises & Summary (5 cells)")
print(f"\nTotal: {len(nb['cells'])} cells (was 12, added {len(nb['cells'])-12})")
print("="*60)
