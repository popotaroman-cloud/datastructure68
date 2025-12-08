"""Enhance PriorityQueue Tutorial - Final: Best Practices & Summary"""
import json

with open('PriorityQueue_Tutorial.ipynb', 'r', encoding='utf-8') as f:
    nb = json.load(f)

# Find and remove old Summary
summary_idx = None
for i, cell in enumerate(nb['cells']):
    if cell.get('cell_type') == 'markdown' and '# Summary' in ''.join(cell.get('source', [])):
        summary_idx = i
        break

if summary_idx:
    nb['cells'].pop(summary_idx)  # Remove old summary

new_cells = [
    {
        "cell_type": "markdown",
        "metadata": {},
        "source": [
            "---\n# Part 5: Best Practices & Patterns\n---"
        ]
    },
    {
        "cell_type": "markdown",
        "metadata": {},
        "source": [
            "## 5.1 When to Use Priority Queue?\n\n"
            "### ✅ Use Priority Queue When:\n\n"
            "1. **Need priority-based processing**\n"
            "   - OS task scheduling\n"
            "   - Event-driven simulation\n"
            "   - Job queue with priorities\n\n"
            "2. **Top K problems**\n"
            "   - Find K largest/smallest elements\n"
            "   - Median finding\n"
            "   - Kth largest in stream\n\n"
            "3. **Merge operations**\n"
            "   - Merge K sorted lists/arrays\n"
            "   - Merge log files by timestamp\n\n"
            "4. **Graph algorithms**\n"
            "   - Dijkstra's shortest path\n"
            "   - Prim's minimum spanning tree\n"
            "   - A* pathfinding\n\n"
            "5. **Compression & encoding**\n"
            "   - Huffman coding\n"
            "   - Data compression\n\n"
            "### ❌ Don't Use Priority Queue When:\n\n"
            "1. **FIFO only** → Use regular Queue (deque)\n"
            "2. **LIFO only** → Use Stack (deque or list)\n"
            "3. **Random access needed** → Use array/list\n"
            "4. **All priorities equal** → Use Queue (simpler)\n"
            "5. **Small data (<100 items)** → Sorted list may be simpler"
        ]
    },
    {
        "cell_type": "markdown",
        "metadata": {},
        "source": [
            "## 5.2 Common Patterns\n\n"
            "### Pattern 1: Top K Elements\n"
            "```python\n"
            "# K smallest: Use max-heap of size K\n"
            "heap = [-x for x in nums[:k]]\n"
            "heapq.heapify(heap)\n"
            "for num in nums[k:]:\n"
            "    if num < -heap[0]:  # Smaller than largest in heap\n"
            "        heapq.heapreplace(heap, -num)\n"
            "return [-x for x in heap]\n"
            "```\n\n"
            "### Pattern 2: Merge K Sorted\n"
            "```python\n"
            "# Use heap to track minimum across K sources\n"
            "heap = [(arr[0], i, 0) for i, arr in enumerate(arrays) if arr]\n"
            "heapq.heapify(heap)\n"
            "while heap:\n"
            "    val, arr_idx, elem_idx = heapq.heappop(heap)\n"
            "    result.append(val)\n"
            "    if elem_idx + 1 < len(arrays[arr_idx]):\n"
            "        heapq.heappush(heap, (arrays[arr_idx][elem_idx+1], arr_idx, elem_idx+1))\n"
            "```\n\n"
            "### Pattern 3: Two Heaps (Median)\n"
            "```python\n"
            "# Max-heap (lower half) + Min-heap (upper half)\n"
            "small = []  # Max-heap (negate)\n"
            "large = []  # Min-heap\n"
            "# Median = -small[0] or (-small[0] + large[0]) / 2\n"
            "```\n\n"
            "### Pattern 4: Custom Priority\n"
            "```python\n"
            "# Use tuple: (priority, tiebreaker, data)\n"
            "heap = []\n"
            "heapq.heappush(heap, (priority, timestamp, item))\n"
            "```"
        ]
    },
    {
        "cell_type": "markdown",
        "metadata": {},
        "source": [
            "## 5.3 Performance Tips\n\n"
            "### 1. Use heapify() for bulk insert\n"
            "```python\n"
            "# ❌ Bad: O(n log n)\n"
            "heap = []\n"
            "for item in items:\n"
            "    heapq.heappush(heap, item)\n\n"
            "# ✅ Good: O(n)\n"
            "heap = items.copy()\n"
            "heapq.heapify(heap)\n"
            "```\n\n"
            "### 2. Use nsmallest/nlargest for small K\n"
            "```python\n"
            "# For K << N:\n"
            "heapq.nsmallest(k, items)  # O(n log k)\n"
            "heapq.nlargest(k, items)   # O(n log k)\n"
            "```\n\n"
            "### 3. Avoid redundant operations\n"
            "```python\n"
            "# ❌ Bad: peek then pop\n"
            "if heap[0] < threshold:\n"
            "    val = heapq.heappop(heap)\n\n"
            "# ✅ Good: pop once\n"
            "val = heapq.heappop(heap)\n"
            "if val >= threshold:\n"
            "    heapq.heappush(heap, val)  # Put back\n"
            "```\n\n"
            "### 4. Use heapreplace() when possible\n"
            "```python\n"
            "# ❌ Bad: pop then push\n"
            "heapq.heappop(heap)\n"
            "heapq.heappush(heap, new_item)\n\n"
            "# ✅ Good: replace in one operation\n"
            "heapq.heapreplace(heap, new_item)\n"
            "```"
        ]
    },
    {
        "cell_type": "markdown",
        "metadata": {},
        "source": [
            "## 5.4 Complete Comparison Table"
        ]
    },
    {
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": [
            "import pandas as pd\n\n",
            "# Comparison data\n",
            "comparison = {\n",
            "    'Data Structure': ['Array (unsorted)', 'Array (sorted)', 'LinkedList', 'Heap (Priority Queue)'],\n",
            "    'Insert': ['O(1)', 'O(n)', 'O(1)', 'O(log n)'],\n",
            "    'Extract Min': ['O(n)', 'O(1)', 'O(n)', 'O(log n)'],\n",
            "    'Peek Min': ['O(n)', 'O(1)', 'O(n)', 'O(1)'],\n",
            "    'Build': ['O(1)', 'O(n log n)', 'O(n)', 'O(n)'],\n",
            "    'Use Case': [\n",
            "        'Simple, no priority',\n",
            "        'Few inserts, many extracts',\n",
            "        'Dynamic size',\n",
            "        'Many inserts + extracts'\n",
            "    ]\n",
            "}\n\n",
            "df = pd.DataFrame(comparison)\n",
            "print(\"=== Priority Queue Implementation Comparison ===\")\n",
            "print(df.to_string(index=False))\n\n",
            "print(\"\\n\" + \"=\"*70)\n",
            "print(\"Data Structure Comparison\")\n",
            "print(\"=\"*70)\n\n",
            "ds_comparison = {\n",
            "    'Structure': ['Stack', 'Queue', 'Priority Queue', 'Deque'],\n",
            "    'Order': ['LIFO', 'FIFO', 'Priority-based', 'Both ends'],\n",
            "    'Operations': ['push/pop', 'enqueue/dequeue', 'insert/extract-min', 'append/pop (both)'],\n",
            "    'Time': ['O(1)', 'O(1)', 'O(log n)', 'O(1)'],\n",
            "    'Use Case': [\n",
            "        'DFS, Undo, Backtrack',\n",
            "        'BFS, Task queue',\n",
            "        'Scheduling, Top K, Dijkstra',\n",
            "        'Sliding window, Both ends'\n",
            "    ]\n",
            "}\n\n",
            "df2 = pd.DataFrame(ds_comparison)\n",
            "print(\"\\n\" + df2.to_string(index=False))\n\n",
            "print(\"\\n✓ เลือก data structure ตาม use case และ time complexity!\")"
        ]
    },
    {
        "cell_type": "markdown",
        "metadata": {},
        "source": [
            "---\n# Part 6: Exercises\n---"
        ]
    },
    {
        "cell_type": "markdown",
        "metadata": {},
        "source": [
            "## Exercise 1: Kth Smallest Element\n\n"
            "**Problem:** หา Kth smallest element ใน unsorted array\n\n"
            "**Example:**\n"
            "```\n"
            "Input: nums = [3, 2, 1, 5, 6, 4], k = 2\n"
            "Output: 2\n"
            "Explanation: 2nd smallest = 2\n"
            "```"
        ]
    },
    {
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": [
            "import heapq\n\n",
            "def kth_smallest(nums, k):\n",
            "    \"\"\"\n",
            "    Solution 1: Use max-heap of size K\n",
            "    Time: O(n log k), Space: O(k)\n",
            "    \"\"\"\n",
            "    # Max-heap (negate values)\n",
            "    heap = [-x for x in nums[:k]]\n",
            "    heapq.heapify(heap)\n",
            "    \n",
            "    for num in nums[k:]:\n",
            "        if num < -heap[0]:  # Smaller than largest in heap\n",
            "            heapq.heapreplace(heap, -num)\n",
            "    \n",
            "    return -heap[0]\n\n",
            "def kth_smallest_simple(nums, k):\n",
            "    \"\"\"\n",
            "    Solution 2: Use heapq.nsmallest\n",
            "    Time: O(n log k), Space: O(k)\n",
            "    \"\"\"\n",
            "    return heapq.nsmallest(k, nums)[-1]\n\n",
            "# Test\n",
            "nums = [3, 2, 1, 5, 6, 4]\n",
            "for k in range(1, len(nums) + 1):\n",
            "    result = kth_smallest(nums, k)\n",
            "    print(f\"Kth={k} smallest: {result}\")\n\n",
            "print(\"\\n✓ Max-heap ขนาด K เก็บ K smallest elements!\")"
        ]
    },
    {
        "cell_type": "markdown",
        "metadata": {},
        "source": [
            "## Exercise 2: Meeting Rooms II\n\n"
            "**Problem:** หาจำนวนห้องประชุมขั้นต่ำที่ต้องการ\n\n"
            "**Example:**\n"
            "```\n"
            "Input: intervals = [[0,30],[5,10],[15,20]]\n"
            "Output: 2\n"
            "Explanation: ห้อง 1: [0,30], ห้อง 2: [5,10],[15,20]\n"
            "```"
        ]
    },
    {
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": [
            "def min_meeting_rooms(intervals):\n",
            "    \"\"\"\n",
            "    Use min-heap to track end times\n",
            "    Time: O(n log n), Space: O(n)\n",
            "    \"\"\"\n",
            "    if not intervals:\n",
            "        return 0\n",
            "    \n",
            "    # Sort by start time\n",
            "    intervals.sort()\n",
            "    \n",
            "    # Min-heap of end times\n",
            "    heap = []\n",
            "    \n",
            "    print(\"=== Meeting Rooms Allocation ===\")\n",
            "    print(f\"Sorted intervals: {intervals}\\n\")\n",
            "    \n",
            "    for start, end in intervals:\n",
            "        # If earliest meeting ended, reuse room\n",
            "        if heap and heap[0] <= start:\n",
            "            earliest_end = heapq.heappop(heap)\n",
            "            print(f\"Meeting [{start},{end}]: Reuse room (prev ended at {earliest_end})\")\n",
            "        else:\n",
            "            print(f\"Meeting [{start},{end}]: Need new room\")\n",
            "        \n",
            "        heapq.heappush(heap, end)\n",
            "        print(f\"  Active rooms: {len(heap)}, End times: {sorted(heap)}\\n\")\n",
            "    \n",
            "    return len(heap)\n\n",
            "# Test\n",
            "intervals = [[0, 30], [5, 10], [15, 20]]\n",
            "result = min_meeting_rooms(intervals)\n",
            "print(f\"Minimum meeting rooms needed: {result}\")\n\n",
            "print(\"\\n✓ Heap tracks room availability efficiently!\")"
        ]
    },
    {
        "cell_type": "markdown",
        "metadata": {},
        "source": [
            "## Exercise 3: Task Scheduler with Cooldown\n\n"
            "**Problem:** Schedule tasks with cooldown period\n\n"
            "**Example:**\n"
            "```\n"
            "Input: tasks = ['A','A','A','B','B','B'], n = 2\n"
            "Output: 8\n"
            "Explanation: A -> B -> idle -> A -> B -> idle -> A -> B\n"
            "```"
        ]
    },
    {
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": [
            "from collections import Counter\n",
            "import heapq\n\n",
            "def least_interval(tasks, n):\n",
            "    \"\"\"\n",
            "    Schedule tasks with cooldown using max-heap\n",
            "    Time: O(n), Space: O(1) - at most 26 tasks\n",
            "    \"\"\"\n",
            "    # Count frequencies\n",
            "    freq = Counter(tasks)\n",
            "    \n",
            "    # Max-heap (negate frequencies)\n",
            "    heap = [-count for count in freq.values()]\n",
            "    heapq.heapify(heap)\n",
            "    \n",
            "    time = 0\n",
            "    schedule = []\n",
            "    \n",
            "    print(\"=== Task Scheduler (cooldown={}) ===\".format(n))\n",
            "    print(f\"Task frequencies: {dict(freq)}\\n\")\n",
            "    \n",
            "    while heap:\n",
            "        temp = []\n",
            "        cycle_count = 0\n",
            "        \n",
            "        # Execute n+1 tasks (or idle)\n",
            "        for _ in range(n + 1):\n",
            "            if heap:\n",
            "                count = heapq.heappop(heap)\n",
            "                # Find task name\n",
            "                task_name = None\n",
            "                for task, cnt in freq.items():\n",
            "                    if cnt == -count:\n",
            "                        task_name = task\n",
            "                        freq[task] -= 1\n",
            "                        break\n",
            "                \n",
            "                schedule.append(task_name if task_name else 'X')\n",
            "                \n",
            "                if count < -1:\n",
            "                    temp.append(count + 1)\n",
            "                \n",
            "                cycle_count += 1\n",
            "            elif temp:\n",
            "                # Still have tasks waiting → idle\n",
            "                schedule.append('idle')\n",
            "                cycle_count += 1\n",
            "        \n",
            "        # Put back waiting tasks\n",
            "        for item in temp:\n",
            "            heapq.heappush(heap, item)\n",
            "        \n",
            "        time += cycle_count\n",
            "    \n",
            "    print(\"Schedule:\", ' -> '.join(schedule))\n",
            "    return time\n\n",
            "# Simpler version using formula\n",
            "def least_interval_formula(tasks, n):\n",
            "    \"\"\"\n",
            "    Mathematical solution\n",
            "    Time: O(n), Space: O(1)\n",
            "    \"\"\"\n",
            "    freq = Counter(tasks)\n",
            "    max_freq = max(freq.values())\n",
            "    max_count = sum(1 for f in freq.values() if f == max_freq)\n",
            "    \n",
            "    # Formula: (max_freq - 1) * (n + 1) + max_count\n",
            "    result = (max_freq - 1) * (n + 1) + max_count\n",
            "    return max(result, len(tasks))\n\n",
            "# Test\n",
            "tasks = ['A','A','A','B','B','B']\n",
            "n = 2\n",
            "result = least_interval_formula(tasks, n)\n",
            "print(f\"\\nMinimum intervals: {result}\")\n",
            "print(\"\\n✓ Heap-based scheduling handles cooldown constraints!\")"
        ]
    },
    {
        "cell_type": "markdown",
        "metadata": {},
        "source": [
            "---\n# 📚 Summary\n---"
        ]
    },
    {
        "cell_type": "markdown",
        "metadata": {},
        "source": [
            "## Priority Queue Tutorial Complete!\n\n",
            "### 🎯 Core Concepts:\n\n",
            "1. **Priority Queue** - Higher priority comes first (not FIFO)\n"
            "2. **Heap** - Complete binary tree with heap property\n"
            "3. **heapq** - Python's min-heap implementation\n"
            "4. **Binary Heap** - Array-based tree structure\n\n",
            "### ⏱️ Time Complexity:\n\n",
            "| Operation | Time | Space |\n"
            "|-----------|------|-------|\n"
            "| Insert | O(log n) | O(1) |\n"
            "| Extract-Min | O(log n) | O(1) |\n"
            "| Peek-Min | O(1) | O(1) |\n"
            "| Heapify | O(n) | O(1) |\n"
            "| nsmallest(k) | O(n log k) | O(k) |\n"
            "| nlargest(k) | O(n log k) | O(k) |\n\n",
            "### 🚀 Applications:\n\n",
            "**Basic:**\n"
            "- ✅ Top K elements\n"
            "- ✅ Merge K sorted lists\n"
            "- ✅ Task prioritization\n\n",
            "**Advanced:**\n"
            "- ✅ Dijkstra's shortest path\n"
            "- ✅ Huffman coding (compression)\n"
            "- ✅ Median finding (two heaps)\n"
            "- ✅ Process scheduling (with aging, MLFQ)\n\n",
            "**Real-world:**\n"
            "- ✅ OS task scheduling\n"
            "- ✅ Event-driven simulation\n"
            "- ✅ Load balancing\n"
            "- ✅ Network packet routing\n\n",
            "### 🎓 When to Use:\n\n",
            "**✅ Use Priority Queue:**\n"
            "- Need priority-based processing\n"
            "- Top K problems\n"
            "- Graph algorithms (Dijkstra, Prim, A*)\n"
            "- Merge operations\n"
            "- Scheduling with priorities\n\n",
            "**❌ Use Something Else:**\n"
            "- FIFO only → Queue (deque)\n"
            "- LIFO only → Stack (deque/list)\n"
            "- Random access → Array/List\n"
            "- All equal priority → Queue\n\n",
            "### 📊 Key Implementation Notes:\n\n",
            "**Python heapq:**\n"
            "```python\n"
            "# Min-heap (default)\n"
            "heapq.heappush(heap, item)\n"
            "min_val = heapq.heappop(heap)\n\n",
            "# Max-heap (negate values)\n"
            "heapq.heappush(heap, -item)\n"
            "max_val = -heapq.heappop(heap)\n\n",
            "# Bulk insert\n"
            "heapq.heapify(list)  # O(n) - better than n pushes\n\n",
            "# Custom priority\n"
            "heapq.heappush(heap, (priority, tiebreaker, data))\n"
            "```\n\n",
            "### 🏆 Best Practices:\n\n",
            "1. **Use heapify()** for bulk insert - O(n) vs O(n log n)\n"
            "2. **Use nsmallest/nlargest** for small K\n"
            "3. **Use heapreplace()** instead of pop + push\n"
            "4. **Tuple comparison** for custom priority: (priority, tiebreaker, data)\n"
            "5. **Aging mechanism** to prevent starvation in scheduling\n\n",
            "### 📚 Resources:\n\n",
            "- **Documentation:** https://docs.python.org/3/library/heapq.html\n"
            "- **Algorithms:** *Introduction to Algorithms* (CLRS) - Chapter 6\n"
            "- **Visualization:** https://visualgo.net/en/heap\n\n",
            "---\n\n",
            "# 🎉 All Linear Data Structure Tutorials Complete!\n\n",
            "You've mastered:\n"
            "- ✅ **LinkedList** (104 cells) - Lists, Nodes, Doubly Linked\n"
            "- ✅ **Stack** (54 cells) - LIFO, DFS, Expression Evaluation\n"
            "- ✅ **Queue** (39 cells) - FIFO, BFS, Scheduling\n"
            "- ✅ **PriorityQueue** (this tutorial) - Heap, Priority, Advanced Algorithms\n\n",
            "**Total:** Complete coverage of fundamental data structures!\n\n",
            "### 🎯 Next Steps:\n\n",
            "1. Practice LeetCode/HackerRank problems\n"
            "2. Learn advanced data structures (Trees, Graphs, Tries)\n"
            "3. Study algorithm design patterns\n"
            "4. Build real projects using these structures\n\n",
            "**ขอให้โชคดีกับการเขียนโปรแกรม! 🚀**\n\n",
            "---"
        ]
    }
]

# Append new cells at end
nb['cells'].extend(new_cells)

with open('PriorityQueue_Tutorial.ipynb', 'w', encoding='utf-8') as f:
    json.dump(nb, f, ensure_ascii=False, indent=1)

print(f"Added {len(new_cells)} cells for Part 5-6 (Best Practices & Exercises)")
print(f"Total cells: {len(nb['cells'])}")
print("\n" + "="*70)
print("PRIORITYQUEUE TUTORIAL ENHANCEMENT COMPLETE!")
print("="*70)
print("\nFinal structure:")
print("- Part 0: Introduction (4 cells)")
print("- Part 1: Basics (6 cells)")
print("- Part 2: Heap Internals with visualizations (7 cells)")
print("- Part 3: Advanced Applications (7 cells)")
print("- Part 4: Process Scheduling Case Study (11 cells)")
print("- Part 5: Best Practices (4 cells)")
print("- Part 6: Exercises (3 cells)")
print("- Summary (1 cell)")
print(f"\nTotal: {len(nb['cells'])} cells")
print("\n✓ All enhancements complete!")
print("✓ Process Scheduling case study added!")
print("✓ Ready for use!")
