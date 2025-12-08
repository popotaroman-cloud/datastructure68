"""Enhance PriorityQueue Tutorial - Part 3: Advanced Applications"""
import json

with open('PriorityQueue_Tutorial.ipynb', 'r', encoding='utf-8') as f:
    nb = json.load(f)

# Find Part 3 position
part3_idx = None
for i, cell in enumerate(nb['cells']):
    if cell.get('cell_type') == 'markdown' and 'Part 3: Applications' in ''.join(cell.get('source', [])):
        part3_idx = i
        break

if part3_idx is None:
    print("ERROR: Could not find Part 3")
    exit(1)

new_cells = [
    {
        "cell_type": "markdown",
        "metadata": {},
        "source": [
            "## 3.4 Median Finding with Two Heaps\n\n"
            "**Problem:** หา median ของ stream ที่มีข้อมูลเข้ามาเรื่อยๆ\n\n"
            "**Solution:** ใช้ 2 heaps!\n"
            "- **Max-heap:** เก็บครึ่งล่าง (smaller half)\n"
            "- **Min-heap:** เก็บครึ่งบน (larger half)\n"
            "- **Median:** = top ของ max-heap (ถ้า odd) หรือ average ของ 2 tops (ถ้า even)\n\n"
            "**Time:** O(log n) insert, O(1) get median"
        ]
    },
    {
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": [
            "import heapq\n\n",
            "class MedianFinder:\n",
            "    \"\"\"Find median in a stream using two heaps\"\"\"\n",
            "    \n",
            "    def __init__(self):\n",
            "        self.small = []  # Max-heap (negate values)\n",
            "        self.large = []  # Min-heap\n",
            "    \n",
            "    def add_num(self, num):\n",
            "        \"\"\"Add number to stream - O(log n)\"\"\"\n",
            "        # Always add to small (max-heap) first\n",
            "        heapq.heappush(self.small, -num)\n",
            "        \n",
            "        # Balance: move largest from small to large\n",
            "        if self.small and self.large and (-self.small[0]) > self.large[0]:\n",
            "            val = -heapq.heappop(self.small)\n",
            "            heapq.heappush(self.large, val)\n",
            "        \n",
            "        # Balance sizes: difference <= 1\n",
            "        if len(self.small) > len(self.large) + 1:\n",
            "            val = -heapq.heappop(self.small)\n",
            "            heapq.heappush(self.large, val)\n",
            "        elif len(self.large) > len(self.small):\n",
            "            val = heapq.heappop(self.large)\n",
            "            heapq.heappush(self.small, -val)\n",
            "    \n",
            "    def find_median(self):\n",
            "        \"\"\"Get current median - O(1)\"\"\"\n",
            "        if len(self.small) > len(self.large):\n",
            "            return -self.small[0]\n",
            "        else:\n",
            "            return (-self.small[0] + self.large[0]) / 2.0\n\n",
            "# Demo\n",
            "mf = MedianFinder()\n",
            "stream = [5, 15, 1, 3, 8, 7, 9, 10, 20]\n\n",
            "print(\"=== Median Finding Demo ===\")\n",
            "for num in stream:\n",
            "    mf.add_num(num)\n",
            "    print(f\"Add {num:2d} → Median: {mf.find_median():.1f} | \"\n",
            "          f\"Small (max): {sorted([-x for x in mf.small], reverse=True)} | \"\n",
            "          f\"Large (min): {sorted(mf.large)}\")\n\n",
            "print(\"\\n✓ Two heaps ทำให้หา median ได้รวดเร็ว O(1)!\")"
        ]
    },
    {
        "cell_type": "markdown",
        "metadata": {},
        "source": [
            "## 3.5 Kth Largest Element Stream\n\n"
            "**Problem:** หา Kth largest element ใน stream\n\n"
            "**Solution:** ใช้ min-heap ขนาด K\n"
            "- เก็บ K largest elements\n"
            "- Root = Kth largest\n\n"
            "**Example:** K=3, stream=[4,5,8,2]\n"
            "- [4] → 3rd largest = 4\n"
            "- [4,5] → 3rd largest = 4\n"
            "- [4,5,8] → 3rd largest = 4\n"
            "- [5,8,4] → 3rd largest = 4 (heap maintains only 3 largest)"
        ]
    },
    {
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": [
            "class KthLargest:\n",
            "    \"\"\"Find Kth largest in stream\"\"\"\n",
            "    \n",
            "    def __init__(self, k, nums):\n",
            "        self.k = k\n",
            "        self.heap = nums\n",
            "        heapq.heapify(self.heap)\n",
            "        \n",
            "        # Keep only K largest\n",
            "        while len(self.heap) > k:\n",
            "            heapq.heappop(self.heap)\n",
            "    \n",
            "    def add(self, val):\n",
            "        \"\"\"Add value and return Kth largest\"\"\"\n",
            "        heapq.heappush(self.heap, val)\n",
            "        if len(self.heap) > self.k:\n",
            "            heapq.heappop(self.heap)\n",
            "        return self.heap[0]  # Root = Kth largest\n\n",
            "# Demo\n",
            "print(\"=== Kth Largest Element (K=3) ===\")\n",
            "kth = KthLargest(3, [4, 5, 8, 2])\n",
            "print(f\"Initial: {sorted(kth.heap, reverse=True)} → 3rd largest: {kth.heap[0]}\")\n\n",
            "stream = [3, 5, 10, 9, 4]\n",
            "for val in stream:\n",
            "    result = kth.add(val)\n",
            "    print(f\"Add {val:2d} → Heap: {sorted(kth.heap, reverse=True)} → 3rd largest: {result}\")\n\n",
            "print(\"\\n✓ Min-heap ขนาด K ทำให้ track Kth largest ได้ง่าย!\")"
        ]
    },
    {
        "cell_type": "markdown",
        "metadata": {},
        "source": [
            "## 3.6 Huffman Coding (Compression)\n\n"
            "**Huffman Coding** = Optimal compression algorithm\n\n"
            "**Idea:**\n"
            "- ตัวอักษรที่ปรากฏบ่อย → short code\n"
            "- ตัวอักษรที่ปรากฏน้อย → long code\n\n"
            "**Algorithm:**\n"
            "1. นับความถี่ของแต่ละตัวอักษร\n"
            "2. สร้าง min-heap ของ nodes (ความถี่)\n"
            "3. Repeat:\n"
            "   - ดึง 2 nodes ที่มีความถี่น้อยสุด\n"
            "   - สร้าง parent node (ความถี่รวม)\n"
            "   - ใส่ parent กลับเข้า heap\n"
            "4. จนเหลือ 1 node → Huffman Tree!\n\n"
            "**Time:** O(n log n)"
        ]
    },
    {
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": [
            "import heapq\n",
            "from collections import Counter\n\n",
            "class HuffmanNode:\n",
            "    def __init__(self, char, freq):\n",
            "        self.char = char\n",
            "        self.freq = freq\n",
            "        self.left = None\n",
            "        self.right = None\n",
            "    \n",
            "    def __lt__(self, other):\n",
            "        return self.freq < other.freq\n\n",
            "def build_huffman_tree(text):\n",
            "    \"\"\"Build Huffman tree from text\"\"\"\n",
            "    # Count frequencies\n",
            "    freq = Counter(text)\n",
            "    print(f\"Frequencies: {dict(freq)}\\n\")\n",
            "    \n",
            "    # Create min-heap of nodes\n",
            "    heap = [HuffmanNode(char, f) for char, f in freq.items()]\n",
            "    heapq.heapify(heap)\n",
            "    \n",
            "    print(\"Building tree:\")\n",
            "    step = 1\n",
            "    \n",
            "    while len(heap) > 1:\n",
            "        # Pop 2 minimum frequency nodes\n",
            "        left = heapq.heappop(heap)\n",
            "        right = heapq.heappop(heap)\n",
            "        \n",
            "        # Create parent\n",
            "        parent = HuffmanNode(None, left.freq + right.freq)\n",
            "        parent.left = left\n",
            "        parent.right = right\n",
            "        \n",
            "        print(f\"{step}. Merge: '{left.char}'({left.freq}) + '{right.char}'({right.freq}) \"\n",
            "              f\"→ Parent({parent.freq})\")\n",
            "        \n",
            "        heapq.heappush(heap, parent)\n",
            "        step += 1\n",
            "    \n",
            "    return heap[0]\n\n",
            "def generate_codes(node, code=\"\", codes={}):\n",
            "    \"\"\"Generate Huffman codes from tree\"\"\"\n",
            "    if node is None:\n",
            "        return\n",
            "    \n",
            "    if node.char is not None:\n",
            "        codes[node.char] = code\n",
            "        return\n",
            "    \n",
            "    generate_codes(node.left, code + \"0\", codes)\n",
            "    generate_codes(node.right, code + \"1\", codes)\n",
            "    return codes\n\n",
            "# Demo\n",
            "text = \"BCAADDDCCACACAC\"\n",
            "print(f\"=== Huffman Coding ===\")\n",
            "print(f\"Text: {text}\\n\")\n",
            "\n",
            "root = build_huffman_tree(text)\n",
            "codes = generate_codes(root)\n",
            "\n",
            "print(\"\\nHuffman Codes:\")\n",
            "for char in sorted(codes.keys()):\n",
            "    print(f\"  '{char}': {codes[char]} (length={len(codes[char])})\")\n",
            "\n",
            "# Calculate compression\n",
            "original_bits = len(text) * 8  # ASCII\n",
            "compressed_bits = sum(len(codes[char]) for char in text)\n",
            "ratio = (1 - compressed_bits / original_bits) * 100\n",
            "\n",
            "print(f\"\\nCompression:\")\n",
            "print(f\"  Original: {original_bits} bits (8 bits/char)\")\n",
            "print(f\"  Compressed: {compressed_bits} bits\")\n",
            "print(f\"  Savings: {ratio:.1f}%\")\n",
            "print(\"\\n✓ Priority Queue ช่วยสร้าง optimal compression tree!\")"
        ]
    },
    {
        "cell_type": "markdown",
        "metadata": {},
        "source": [
            "## 3.7 Dijkstra's Shortest Path Preview\n\n"
            "**Dijkstra's Algorithm** = หา shortest path จาก source ไปทุก node\n\n"
            "**Why Priority Queue?**\n"
            "- ต้องเลือก node ที่มีระยะทางสั้นที่สุดใน frontier\n"
            "- Priority Queue ทำให้ extract minimum ได้เร็ว O(log n)\n\n"
            "**Algorithm:**\n"
            "1. distance[source] = 0, ที่เหลือ = ∞\n"
            "2. Priority Queue: [(0, source)]\n"
            "3. While PQ not empty:\n"
            "   - (dist, node) = extract minimum\n"
            "   - For each neighbor:\n"
            "     - new_dist = dist + edge_weight\n"
            "     - If new_dist < distance[neighbor]:\n"
            "       - Update distance[neighbor]\n"
            "       - Insert (new_dist, neighbor) to PQ\n\n"
            "**Time:** O((V + E) log V) with binary heap"
        ]
    },
    {
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": [
            "import heapq\n",
            "from collections import defaultdict\n\n",
            "def dijkstra(graph, start):\n",
            "    \"\"\"Dijkstra's shortest path algorithm\"\"\"\n",
            "    # Initialize distances\n",
            "    distances = {node: float('inf') for node in graph}\n",
            "    distances[start] = 0\n",
            "    \n",
            "    # Priority Queue: (distance, node)\n",
            "    pq = [(0, start)]\n",
            "    visited = set()\n",
            "    \n",
            "    print(f\"=== Dijkstra from '{start}' ===\")\n",
            "    print(f\"Initial: distances = {distances}\\n\")\n",
            "    \n",
            "    step = 1\n",
            "    while pq:\n",
            "        dist, node = heapq.heappop(pq)\n",
            "        \n",
            "        if node in visited:\n",
            "            continue\n",
            "        \n",
            "        visited.add(node)\n",
            "        print(f\"{step}. Visit '{node}' (dist={dist})\")\n",
            "        \n",
            "        # Relax edges\n",
            "        for neighbor, weight in graph[node]:\n",
            "            if neighbor not in visited:\n",
            "                new_dist = dist + weight\n",
            "                \n",
            "                if new_dist < distances[neighbor]:\n",
            "                    distances[neighbor] = new_dist\n",
            "                    heapq.heappush(pq, (new_dist, neighbor))\n",
            "                    print(f\"   → Update '{neighbor}': {distances[neighbor]} (via '{node}')\")\n",
            "        \n",
            "        step += 1\n",
            "    \n",
            "    return distances\n\n",
            "# Example graph\n",
            "graph = {\n",
            "    'A': [('B', 4), ('C', 2)],\n",
            "    'B': [('C', 1), ('D', 5)],\n",
            "    'C': [('D', 8), ('E', 10)],\n",
            "    'D': [('E', 2)],\n",
            "    'E': []\n",
            "}\n\n",
            "distances = dijkstra(graph, 'A')\n",
            "\n",
            "print(\"\\nShortest distances from 'A':\")\n",
            "for node in sorted(distances.keys()):\n",
            "    print(f\"  A → {node}: {distances[node]}\")\n",
            "\n",
            "print(\"\\n✓ Priority Queue ทำให้ Dijkstra มีประสิทธิภาพ!\")"
        ]
    }
]

# Insert after last cell of Part 3 (before Summary)
# Find Summary position
summary_idx = None
for i, cell in enumerate(nb['cells']):
    if cell.get('cell_type') == 'markdown' and 'Summary' in ''.join(cell.get('source', [])) and i > part3_idx:
        summary_idx = i
        break

if summary_idx:
    nb['cells'][summary_idx:summary_idx] = new_cells
else:
    # Insert at end if no summary found
    nb['cells'].extend(new_cells)

with open('PriorityQueue_Tutorial.ipynb', 'w', encoding='utf-8') as f:
    json.dump(nb, f, ensure_ascii=False, indent=1)

print(f"Added {len(new_cells)} cells for Part 3 advanced applications")
print(f"Total cells: {len(nb['cells'])}")
print("\nNext: Run enhance_priorityqueue_scheduling.py for Process Scheduling case study")
