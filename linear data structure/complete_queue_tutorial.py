"""Complete Queue Tutorial - Condensed version"""
import json

with open('Queue_Tutorial.ipynb', 'r', encoding='utf-8') as f:
    nb = json.load(f)

cells = []

# Part 1: Basics
cells.extend([
    {"cell_type": "markdown", "metadata": {}, "source": ["---\n# Part 1: Basics\n---"]},
    {"cell_type": "markdown", "metadata": {}, "source": [
        "## 1.1 Queue Operations\n\n**FIFO (First-In-First-Out)**\n\n"
        "- enqueue(): Add to rear - O(1)\n"
        "- dequeue(): Remove from front - O(1)\n"
        "- front(): View front - O(1)"
    ]},
    {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": [
        "from collections import deque\n\n"
        "queue = deque()\n"
        "for val in [10, 20, 30]:\n"
        "    queue.append(val)\n"
        "    print(f'Enqueue {val}: {list(queue)}')\n\n"
        "while queue:\n"
        "    print(f'Dequeue {queue.popleft()}')"
    ]},
    {"cell_type": "markdown", "metadata": {}, "source": [
        "## 1.2 deque vs list\n\n"
        "**deque:** O(1) enqueue & dequeue\n\n"
        "**list:** O(n) for pop(0) - DON'T USE!"
    ]},
    {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": [
        "import time\n\n"
        "size = 10000\n\n"
        "# deque - fast\n"
        "q = deque()\n"
        "start = time.time()\n"
        "for i in range(size): q.append(i)\n"
        "for i in range(size): q.popleft()\n"
        "print(f'deque: {time.time()-start:.4f}s')\n\n"
        "# list - slow\n"
        "q = []\n"
        "start = time.time()\n"
        "for i in range(size): q.append(i)\n"
        "for i in range(size): q.pop(0)\n"
        "print(f'list: {time.time()-start:.4f}s')"
    ]}
])

# Part 2: BFS
cells.extend([
    {"cell_type": "markdown", "metadata": {}, "source": ["---\n# Part 2: BFS Application\n---"]},
    {"cell_type": "markdown", "metadata": {}, "source": [
        "## 2.1 Breadth-First Search\n\n"
        "**BFS uses Queue** - explore level by level\n\n"
        "**Time:** O(V+E), **Space:** O(V)"
    ]},
    {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": [
        "from collections import defaultdict, deque\n\n"
        "class Graph:\n"
        "    def __init__(self):\n"
        "        self.graph = defaultdict(list)\n"
        "    def add_edge(self, u, v):\n"
        "        self.graph[u].append(v)\n"
        "        self.graph[v].append(u)\n"
        "    def bfs(self, start):\n"
        "        visited = {start}\n"
        "        queue = deque([start])\n"
        "        result = []\n"
        "        while queue:\n"
        "            node = queue.popleft()\n"
        "            result.append(node)\n"
        "            for neighbor in sorted(self.graph[node]):\n"
        "                if neighbor not in visited:\n"
        "                    visited.add(neighbor)\n"
        "                    queue.append(neighbor)\n"
        "        return result\n\n"
        "g = Graph()\n"
        "for u, v in [(1,2), (1,3), (2,4), (2,5)]:\n"
        "    g.add_edge(u, v)\n"
        "print(f'BFS from 1: {g.bfs(1)}')"
    ]}
])

# Part 3: Summary
cells.append({
    "cell_type": "markdown", "metadata": {}, "source": [
        "---\n# Summary\n---\n\n"
        "## Queue Tutorial Complete!\n\n"
        "### Key Points:\n\n"
        "1. **FIFO** - First-In-First-Out\n"
        "2. **deque** - Best for Queue (O(1))\n"
        "3. **Applications:** BFS, Task Scheduling\n\n"
        "### Complexity:\n"
        "- Enqueue: O(1)\n"
        "- Dequeue: O(1) with deque\n\n"
        "### When to Use:\n"
        "✅ FIFO needed\n"
        "✅ BFS algorithm\n"
        "✅ Task scheduling\n\n"
        "❌ LIFO (use Stack)\n"
        "❌ Priority (use PriorityQueue)\n\n"
        "---\n## Next: PriorityQueue Tutorial"
    ]
})

nb['cells'].extend(cells)

with open('Queue_Tutorial.ipynb', 'w', encoding='utf-8') as f:
    json.dump(nb, f, ensure_ascii=False, indent=1)

print(f"Added {len(cells)} cells")
print(f"Total: {len(nb['cells'])} cells")
print("\nQUEUE TUTORIAL COMPLETE!")
print("Next: PriorityQueue Tutorial")
