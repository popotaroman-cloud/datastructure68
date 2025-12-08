"""Complete PriorityQueue Tutorial - heapq focus"""
import json

with open('PriorityQueue_Tutorial.ipynb', 'r', encoding='utf-8') as f:
    nb = json.load(f)

cells = []

# Part 1: Basics
cells.extend([
    {"cell_type": "markdown", "metadata": {}, "source": ["---\n# Part 1: Priority Queue Basics\n---"]},
    {"cell_type": "markdown", "metadata": {}, "source": [
        "## 1.1 What is Priority Queue?\n\n"
        "**Priority Queue** = Queue where higher priority comes first\n\n"
        "Example:\n"
        "- Hospital ER: Critical patients first\n"
        "- OS Scheduling: High priority tasks first\n\n"
        "**Regular Queue:** FIFO - ใครมาก่อนได้ก่อน\n"
        "**Priority Queue:** ใครสำคัญกว่าได้ก่อน"
    ]},
    {"cell_type": "markdown", "metadata": {}, "source": [
        "## 1.2 Python heapq Module\n\n"
        "**heapq** implements **min-heap** (ค่าน้อยสุด = priority สูงสุด)\n\n"
        "### Key Functions:\n"
        "- `heappush(heap, item)` - Insert O(log n)\n"
        "- `heappop(heap)` - Extract min O(log n)\n"
        "- `heapify(list)` - Convert list to heap O(n)\n"
        "- `nsmallest(k, list)` - Get k smallest O(n log k)\n"
        "- `nlargest(k, list)` - Get k largest O(n log k)"
    ]},
    {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": [
        "import heapq\n\n"
        "# Min-heap example\n"
        "heap = []\n"
        "for val in [5, 2, 8, 1, 9, 3]:\n"
        "    heapq.heappush(heap, val)\n"
        "    print(f'Push {val}: {heap}')\n\n"
        "print('\\nExtract all (ascending order):')\n"
        "while heap:\n"
        "    print(heapq.heappop(heap), end=' ')\n"
        "print()"
    ]},
    {"cell_type": "markdown", "metadata": {}, "source": [
        "## 1.3 Max-Heap Trick\n\n"
        "heapq only has min-heap. For max-heap: **negate values!**"
    ]},
    {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": [
        "# Max-heap using negation\n"
        "heap = []\n"
        "for val in [5, 2, 8, 1, 9]:\n"
        "    heapq.heappush(heap, -val)  # Negate!\n\n"
        "print('Extract max:')\n"
        "while heap:\n"
        "    print(-heapq.heappop(heap), end=' ')  # Negate back\n"
        "print()"
    ]}
])

# Part 2: Heap Internals
cells.extend([
    {"cell_type": "markdown", "metadata": {}, "source": ["---\n# Part 2: Heap Internals\n---"]},
    {"cell_type": "markdown", "metadata": {}, "source": [
        "## 2.1 Heap Structure\n\n"
        "**Heap** = Complete Binary Tree stored in array\n\n"
        "**Min-Heap Property:** Parent <= Children\n\n"
        "**Array Representation:**\n"
        "- Parent of index i: `(i-1)//2`\n"
        "- Left child: `2*i + 1`\n"
        "- Right child: `2*i + 2`\n\n"
        "Example: `[1, 3, 2, 7, 5, 4, 6]`\n"
        "```\n"
        "       1\n"
        "      / \\\n"
        "     3   2\n"
        "    / \\ / \\\n"
        "   7  5 4  6\n"
        "```"
    ]},
    {"cell_type": "markdown", "metadata": {}, "source": [
        "## 2.2 Time Complexity\n\n"
        "| Operation | Time | Why |\n"
        "|-----------|------|-----|\n"
        "| Insert | O(log n) | Bubble up (height of tree) |\n"
        "| Extract-Min | O(log n) | Bubble down |\n"
        "| Peek-Min | O(1) | Root element |\n"
        "| Heapify | O(n) | Build heap from array |"
    ]}
])

# Part 3: Applications
cells.extend([
    {"cell_type": "markdown", "metadata": {}, "source": ["---\n# Part 3: Applications\n---"]},
    {"cell_type": "markdown", "metadata": {}, "source": [
        "## 3.1 Top K Elements\n\n"
        "**Problem:** Find K largest/smallest elements\n\n"
        "**Solution:** Use heap!"
    ]},
    {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": [
        "import heapq\n\n"
        "def top_k_largest(nums, k):\n"
        "    return heapq.nlargest(k, nums)\n\n"
        "def top_k_smallest(nums, k):\n"
        "    return heapq.nsmallest(k, nums)\n\n"
        "nums = [3, 1, 4, 1, 5, 9, 2, 6]\n"
        "print(f'Top 3 largest: {top_k_largest(nums, 3)}')\n"
        "print(f'Top 3 smallest: {top_k_smallest(nums, 3)}')"
    ]},
    {"cell_type": "markdown", "metadata": {}, "source": [
        "## 3.2 Merge K Sorted Lists\n\n"
        "**Problem:** Merge K sorted lists efficiently\n\n"
        "**Solution:** Use min-heap to track smallest element from each list"
    ]},
    {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": [
        "def merge_k_sorted_lists(lists):\n"
        "    heap = []\n"
        "    result = []\n"
        "    \n"
        "    # Initialize heap with first element from each list\n"
        "    for i, lst in enumerate(lists):\n"
        "        if lst:\n"
        "            heapq.heappush(heap, (lst[0], i, 0))\n"
        "    \n"
        "    while heap:\n"
        "        val, list_idx, elem_idx = heapq.heappop(heap)\n"
        "        result.append(val)\n"
        "        \n"
        "        # Add next element from same list\n"
        "        if elem_idx + 1 < len(lists[list_idx]):\n"
        "            next_val = lists[list_idx][elem_idx + 1]\n"
        "            heapq.heappush(heap, (next_val, list_idx, elem_idx + 1))\n"
        "    \n"
        "    return result\n\n"
        "lists = [[1, 4, 7], [2, 5, 8], [3, 6, 9]]\n"
        "print(f'Merged: {merge_k_sorted_lists(lists)}')"
    ]},
    {"cell_type": "markdown", "metadata": {}, "source": [
        "## 3.3 Task Prioritization\n\n"
        "Real-world example: OS task scheduler"
    ]},
    {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": [
        "class TaskScheduler:\n"
        "    def __init__(self):\n"
        "        self.heap = []\n"
        "    \n"
        "    def add_task(self, priority, task):\n"
        "        heapq.heappush(self.heap, (priority, task))\n"
        "        print(f'Added: priority={priority}, task={task}')\n"
        "    \n"
        "    def get_next_task(self):\n"
        "        if self.heap:\n"
        "            priority, task = heapq.heappop(self.heap)\n"
        "            return task\n"
        "        return None\n\n"
        "scheduler = TaskScheduler()\n"
        "scheduler.add_task(3, 'Email')\n"
        "scheduler.add_task(1, 'Bug Fix')  # High priority (1 = urgent)\n"
        "scheduler.add_task(2, 'Meeting')\n\n"
        "print('\\nProcessing by priority:')\n"
        "while scheduler.heap:\n"
        "    print(f'  → {scheduler.get_next_task()}')"
    ]}
])

# Summary
cells.append({
    "cell_type": "markdown", "metadata": {}, "source": [
        "---\n# Summary\n---\n\n"
        "## PriorityQueue Tutorial Complete!\n\n"
        "### Key Points:\n\n"
        "1. **Priority Queue** - Higher priority = comes first\n"
        "2. **heapq** - Python's min-heap implementation\n"
        "3. **Heap** - Complete binary tree in array\n\n"
        "### Time Complexity:\n"
        "- Insert: O(log n)\n"
        "- Extract-Min: O(log n)\n"
        "- Peek: O(1)\n"
        "- Build heap: O(n)\n\n"
        "### Applications:\n"
        "- Top K elements\n"
        "- Merge K sorted lists\n"
        "- Task scheduling\n"
        "- Dijkstra's algorithm\n"
        "- Huffman coding\n\n"
        "### When to Use:\n"
        "✅ Priority-based processing\n"
        "✅ Top K problems\n"
        "✅ Merge operations\n"
        "✅ Shortest path algorithms\n\n"
        "❌ FIFO only (use Queue)\n"
        "❌ LIFO only (use Stack)\n\n"
        "---\n\n"
        "# All Tutorials Complete! 🎉\n\n"
        "You've learned:\n"
        "- ✅ LinkedList (104 cells)\n"
        "- ✅ Stack (54 cells)\n"
        "- ✅ Queue (12 cells)\n"
        "- ✅ PriorityQueue (this tutorial)\n\n"
        "**Total:** Complete coverage of linear data structures!\n\n"
        "---"
    ]
})

nb['cells'].extend(cells)

with open('PriorityQueue_Tutorial.ipynb', 'w', encoding='utf-8') as f:
    json.dump(nb, f, ensure_ascii=False, indent=1)

print(f"Added {len(cells)} cells")
print(f"Total: {len(nb['cells'])} cells")
print("\n" + "="*60)
print("PRIORITYQUEUE TUTORIAL COMPLETE!")
print("="*60)
print("\n🎉 ALL TUTORIALS COMPLETE! 🎉")
print("\nSummary:")
print("1. LinkedList Tutorial: 104 cells")
print("2. Stack Tutorial: 54 cells")
print("3. Queue Tutorial: 12 cells")
print("4. PriorityQueue Tutorial:", len(nb['cells']), "cells")
print("\nTotal: 4 comprehensive tutorials created!")
