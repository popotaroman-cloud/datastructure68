"""
Add remaining sections to Stack Tutorial - Final sections
DFS, Backtracking, Best Practices, Solutions, Summary
"""

import json

with open('Stack_Tutorial.ipynb', 'r', encoding='utf-8') as f:
    nb = json.load(f)

final_cells = []

# DFS Section
final_cells.append({
    "cell_type": "markdown",
    "metadata": {},
    "source": [
        "## 3.2 Depth-First Search (DFS)\n",
        "\n",
        "DFS uses Stack (LIFO) to explore graphs deeply.\n",
        "\n",
        "**Time:** O(V+E), **Space:** O(V)"
    ]
})

final_cells.append({
    "cell_type": "code",
    "execution_count": None,
    "metadata": {},
    "outputs": [],
    "source": [
        "from collections import deque, defaultdict\n",
        "\n",
        "class Graph:\n",
        "    def __init__(self):\n",
        "        self.graph = defaultdict(list)\n",
        "    \n",
        "    def add_edge(self, u, v):\n",
        "        self.graph[u].append(v)\n",
        "        self.graph[v].append(u)\n",
        "    \n",
        "    def dfs_iterative(self, start):\n",
        "        visited = set()\n",
        "        stack = deque([start])\n",
        "        result = []\n",
        "        \n",
        "        while stack:\n",
        "            node = stack.pop()\n",
        "            if node in visited:\n",
        "                continue\n",
        "            visited.add(node)\n",
        "            result.append(node)\n",
        "            print(f\"Visit: {node}\")\n",
        "            \n",
        "            for neighbor in sorted(self.graph[node], reverse=True):\n",
        "                if neighbor not in visited:\n",
        "                    stack.append(neighbor)\n",
        "        \n",
        "        return result\n",
        "\n",
        "# Test\n",
        "g = Graph()\n",
        "for u, v in [(1,2), (1,4), (2,3), (2,5), (3,6), (4,5), (5,6)]:\n",
        "    g.add_edge(u, v)\n",
        "\n",
        "print(\"DFS from node 1:\")\n",
        "result = g.dfs_iterative(1)\n",
        "print(f\"Order: {result}\")"
    ]
})

# Render DFS diagram
final_cells.append({
    "cell_type": "code",
    "execution_count": None,
    "metadata": {},
    "outputs": [],
    "source": [
        "with open('diagrams/stack/dfs_traversal.puml', 'r', encoding='utf-8') as f:\n",
        "    display(render_plantuml(f.read()))"
    ]
})

# Backtracking
final_cells.append({
    "cell_type": "markdown",
    "metadata": {},
    "source": [
        "## 3.3 Backtracking (N-Queens)\n",
        "\n",
        "Stack manages choices and backtracking."
    ]
})

final_cells.append({
    "cell_type": "code",
    "execution_count": None,
    "metadata": {},
    "outputs": [],
    "source": [
        "def solve_n_queens(n):\n",
        "    def is_safe(board, row, col):\n",
        "        for i in range(row):\n",
        "            if board[i] == col or abs(board[i] - col) == abs(i - row):\n",
        "                return False\n",
        "        return True\n",
        "    \n",
        "    solutions = []\n",
        "    stack = deque([(0, [])])\n",
        "    \n",
        "    while stack:\n",
        "        row, board = stack.pop()\n",
        "        \n",
        "        if row == n:\n",
        "            solutions.append(board[:])\n",
        "            continue\n",
        "        \n",
        "        for col in range(n-1, -1, -1):\n",
        "            if is_safe(board, row, col):\n",
        "                stack.append((row + 1, board + [col]))\n",
        "    \n",
        "    return solutions\n",
        "\n",
        "# Solve 4-Queens\n",
        "solutions = solve_n_queens(4)\n",
        "print(f\"Found {len(solutions)} solutions\")\n",
        "\n",
        "for i, sol in enumerate(solutions, 1):\n",
        "    print(f\"\\nSolution {i}:\")\n",
        "    for row in range(4):\n",
        "        print(''.join('Q ' if sol[row]==col else '. ' for col in range(4)))"
    ]
})

# Best Practices
final_cells.append({
    "cell_type": "markdown",
    "metadata": {},
    "source": [
        "---\n",
        "\n",
        "# Part 4: Best Practices\n",
        "\n",
        "## When to Use Stack:\n",
        "\n",
        "- LIFO behavior\n",
        "- Nested structures\n",
        "- Backtracking\n",
        "- Expression evaluation\n",
        "\n",
        "## Stack vs Others:\n",
        "\n",
        "- FIFO needed → Queue\n",
        "- Random access → Array\n",
        "- Priority → Priority Queue\n",
        "- Fast search → Hash Table"
    ]
})

# Exercise Solutions
final_cells.append({
    "cell_type": "markdown",
    "metadata": {},
    "source": [
        "---\n",
        "\n",
        "# Part 5: Exercise Solutions\n",
        "\n",
        "---"
    ]
})

final_cells.append({
    "cell_type": "code",
    "execution_count": None,
    "metadata": {},
    "outputs": [],
    "source": [
        "# Exercise 1: Reverse String\n",
        "def reverse_string(s):\n",
        "    stack = deque(s)\n",
        "    return ''.join(stack.pop() for _ in range(len(stack)))\n",
        "\n",
        "print(f\"Reverse 'HELLO': {reverse_string('HELLO')}\")"
    ]
})

final_cells.append({
    "cell_type": "code",
    "execution_count": None,
    "metadata": {},
    "outputs": [],
    "source": [
        "# Exercise 3: Min Stack\n",
        "class MinStack:\n",
        "    def __init__(self):\n",
        "        self.stack = deque()\n",
        "        self.min_stack = deque()\n",
        "    \n",
        "    def push(self, val):\n",
        "        self.stack.append(val)\n",
        "        if not self.min_stack or val <= self.min_stack[-1]:\n",
        "            self.min_stack.append(val)\n",
        "    \n",
        "    def pop(self):\n",
        "        val = self.stack.pop()\n",
        "        if val == self.min_stack[-1]:\n",
        "            self.min_stack.pop()\n",
        "        return val\n",
        "    \n",
        "    def get_min(self):\n",
        "        return self.min_stack[-1]\n",
        "\n",
        "# Test\n",
        "ms = MinStack()\n",
        "for val in [5, 3, 7, 2]:\n",
        "    ms.push(val)\n",
        "    print(f\"Push {val}, Min: {ms.get_min()}\")"
    ]
})

# Summary
final_cells.append({
    "cell_type": "markdown",
    "metadata": {},
    "source": [
        "---\n",
        "\n",
        "# Summary\n",
        "\n",
        "## Stack Tutorial Complete!\n",
        "\n",
        "### Key Learnings:\n",
        "\n",
        "1. **LIFO Principle** - Last-In-First-Out\n",
        "2. **O(1) Operations** - Push, Pop, Peek\n",
        "3. **Implementation** - collections.deque is best\n",
        "4. **Applications:**\n",
        "   - Expression Evaluation (Infix/Postfix)\n",
        "   - DFS & Backtracking\n",
        "   - Browser History, Undo/Redo\n",
        "   - Bracket Matching\n",
        "\n",
        "### Time Complexities:\n",
        "\n",
        "- Push: O(1)\n",
        "- Pop: O(1)\n",
        "- Peek: O(1)\n",
        "- Search: O(n)\n",
        "\n",
        "### When to Use:\n",
        "\n",
        "✅ LIFO access pattern  \n",
        "✅ Nested structures  \n",
        "✅ Backtracking algorithms  \n",
        "✅ Expression parsing  \n",
        "\n",
        "❌ FIFO needed (use Queue)  \n",
        "❌ Random access (use Array)  \n",
        "❌ Priority needed (use PriorityQueue)  \n",
        "\n",
        "---\n",
        "\n",
        "## Next: Queue Tutorial\n",
        "\n",
        "Learn about FIFO (First-In-First-Out) data structure!\n",
        "\n",
        "---"
    ]
})

# Add cells
nb['cells'].extend(final_cells)

# Save
with open('Stack_Tutorial.ipynb', 'w', encoding='utf-8') as f:
    json.dump(nb, f, ensure_ascii=False, indent=1)

print(f"Added {len(final_cells)} cells")
print(f"Total Stack Tutorial cells: {len(nb['cells'])}")
print("\n" + "="*60)
print("STACK TUTORIAL COMPLETE!")
print("="*60)
print("\nNext: Queue Tutorial")
