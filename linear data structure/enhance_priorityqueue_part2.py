"""Enhance PriorityQueue Tutorial - Part 2: Heap Visualizations & Internals"""
import json

with open('PriorityQueue_Tutorial.ipynb', 'r', encoding='utf-8') as f:
    nb = json.load(f)

# Find Part 2 position (search for "Part 2: Heap Internals")
part2_idx = None
for i, cell in enumerate(nb['cells']):
    if cell.get('cell_type') == 'markdown' and 'Part 2: Heap Internals' in ''.join(cell.get('source', [])):
        part2_idx = i
        break

if part2_idx is None:
    print("ERROR: Could not find Part 2")
    exit(1)

new_cells = [
    {
        "cell_type": "markdown",
        "metadata": {},
        "source": [
            "## 2.0 Heap Visualization Function\n\n"
            "เราจะสร้างฟังก์ชันช่วย visualize heap structure"
        ]
    },
    {
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": [
            "def visualize_heap(heap_array, title=\"Min-Heap Structure\"):\n",
            "    \"\"\"Visualize heap as tree and array\"\"\"\n",
            "    if not heap_array:\n",
            "        print(\"Empty heap\")\n",
            "        return\n",
            "    \n",
            "    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))\n",
            "    \n",
            "    # --- Left: Array representation ---\n",
            "    ax1.set_xlim(0, len(heap_array) + 1)\n",
            "    ax1.set_ylim(-1, 2)\n",
            "    ax1.axis('off')\n",
            "    ax1.set_title('Array Representation', fontsize=12, fontweight='bold')\n",
            "    \n",
            "    box_width = 0.8\n",
            "    for i, val in enumerate(heap_array):\n",
            "        # Draw box\n",
            "        rect = patches.Rectangle((i + 0.5, 0.5), box_width, 0.8,\n",
            "                                linewidth=2, edgecolor='black',\n",
            "                                facecolor='lightblue' if i == 0 else 'lightgray')\n",
            "        ax1.add_patch(rect)\n",
            "        \n",
            "        # Value\n",
            "        ax1.text(i + 0.5 + box_width/2, 0.9, str(val),\n",
            "                ha='center', va='center', fontsize=12, fontweight='bold')\n",
            "        \n",
            "        # Index\n",
            "        ax1.text(i + 0.5 + box_width/2, 0.2, f'[{i}]',\n",
            "                ha='center', va='center', fontsize=9, color='blue')\n",
            "    \n",
            "    # --- Right: Tree structure ---\n",
            "    ax2.set_xlim(-1, 8)\n",
            "    ax2.set_ylim(-1, 4)\n",
            "    ax2.axis('off')\n",
            "    ax2.set_title('Tree Structure', fontsize=12, fontweight='bold')\n",
            "    \n",
            "    def draw_node(idx, x, y, level_width):\n",
            "        if idx >= len(heap_array):\n",
            "            return\n",
            "        \n",
            "        val = heap_array[idx]\n",
            "        \n",
            "        # Draw node\n",
            "        circle = patches.Circle((x, y), 0.4, facecolor='lightblue' if idx == 0 else 'lightgray',\n",
            "                              edgecolor='black', linewidth=2)\n",
            "        ax2.add_patch(circle)\n",
            "        ax2.text(x, y, str(val), ha='center', va='center',\n",
            "                fontsize=12, fontweight='bold')\n",
            "        \n",
            "        # Draw children\n",
            "        left_idx = 2 * idx + 1\n",
            "        right_idx = 2 * idx + 2\n",
            "        \n",
            "        if left_idx < len(heap_array):\n",
            "            left_x = x - level_width\n",
            "            left_y = y - 1.2\n",
            "            ax2.plot([x, left_x], [y - 0.4, left_y + 0.4], 'k-', linewidth=1.5)\n",
            "            draw_node(left_idx, left_x, left_y, level_width / 2)\n",
            "        \n",
            "        if right_idx < len(heap_array):\n",
            "            right_x = x + level_width\n",
            "            right_y = y - 1.2\n",
            "            ax2.plot([x, right_x], [y - 0.4, right_y + 0.4], 'k-', linewidth=1.5)\n",
            "            draw_node(right_idx, right_x, right_y, level_width / 2)\n",
            "    \n",
            "    draw_node(0, 4, 3, 2)\n",
            "    \n",
            "    plt.suptitle(title, fontsize=14, fontweight='bold', y=0.98)\n",
            "    plt.tight_layout()\n",
            "    plt.show()\n",
            "\n",
            "# Test visualization\n",
            "import heapq\n",
            "heap = []\n",
            "for val in [5, 2, 8, 1, 9, 3, 7]:\n",
            "    heapq.heappush(heap, val)\n",
            "\n",
            "visualize_heap(heap, \"Min-Heap: [5,2,8,1,9,3,7]\")\n",
            "\n",
            "print(\"\\n✓ Array และ Tree แสดง structure เดียวกัน!\")\n",
            "print(f\"✓ Root (minimum): {heap[0]}\")"
        ]
    },
    {
        "cell_type": "markdown",
        "metadata": {},
        "source": [
            "## 2.3 Heap Operations: Insert (Bubble-Up)\n\n"
            "**การ Insert ใน Heap:**\n"
            "1. เพิ่ม element ที่ท้าย array\n"
            "2. **Bubble-up:** เปรียบเทียบกับ parent\n"
            "3. ถ้าเล็กกว่า parent → swap\n"
            "4. ทำซ้ำจนถึง root หรือ parent เล็กกว่า\n\n"
            "**Time Complexity:** O(log n) - สูงสุดเท่ากับความสูงของ tree"
        ]
    },
    {
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": [
            "def manual_heap_insert(heap, value):\n",
            "    \"\"\"Manual heap insert with visualization\"\"\"\n",
            "    heap.append(value)\n",
            "    print(f\"1. Add {value} at end: {heap}\")\n",
            "    \n",
            "    # Bubble-up\n",
            "    idx = len(heap) - 1\n",
            "    step = 2\n",
            "    \n",
            "    while idx > 0:\n",
            "        parent_idx = (idx - 1) // 2\n",
            "        \n",
            "        print(f\"{step}. Compare heap[{idx}]={heap[idx]} with parent heap[{parent_idx}]={heap[parent_idx]}\")\n",
            "        \n",
            "        if heap[idx] < heap[parent_idx]:\n",
            "            print(f\"   → Swap! {heap[idx]} < {heap[parent_idx]}\")\n",
            "            heap[idx], heap[parent_idx] = heap[parent_idx], heap[idx]\n",
            "            print(f\"   → Result: {heap}\")\n",
            "            idx = parent_idx\n",
            "            step += 1\n",
            "        else:\n",
            "            print(f\"   → Stop! Heap property satisfied\")\n",
            "            break\n",
            "    \n",
            "    return heap\n\n",
            "# Demo\n",
            "print(\"=== Manual Insert Demo ===\")\n",
            "heap = [1, 3, 2, 7, 5, 4]\n",
            "print(f\"Initial heap: {heap}\\n\")\n",
            "\n",
            "manual_heap_insert(heap, 0)  # Insert 0 (new minimum)\n",
            "print(f\"\\nFinal heap: {heap}\")\n",
            "visualize_heap(heap, \"After inserting 0\")"
        ]
    },
    {
        "cell_type": "markdown",
        "metadata": {},
        "source": [
            "## 2.4 Heap Operations: Extract-Min (Bubble-Down)\n\n"
            "**การ Extract-Min:**\n"
            "1. เก็บ root (minimum) ไว้\n"
            "2. ย้าย element สุดท้ายมาที่ root\n"
            "3. **Bubble-down:** เปรียบเทียบกับ children\n"
            "4. Swap กับ child ที่เล็กกว่า\n"
            "5. ทำซ้ำจนเป็น leaf หรือเล็กกว่า children ทั้งคู่\n\n"
            "**Time Complexity:** O(log n)"
        ]
    },
    {
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": [
            "def manual_heap_extract_min(heap):\n",
            "    \"\"\"Manual extract-min with visualization\"\"\"\n",
            "    if not heap:\n",
            "        return None\n",
            "    \n",
            "    min_val = heap[0]\n",
            "    print(f\"1. Extract minimum: {min_val}\")\n",
            "    \n",
            "    # Move last to root\n",
            "    heap[0] = heap[-1]\n",
            "    heap.pop()\n",
            "    print(f\"2. Move last element to root: {heap}\")\n",
            "    \n",
            "    if not heap:\n",
            "        return min_val\n",
            "    \n",
            "    # Bubble-down\n",
            "    idx = 0\n",
            "    n = len(heap)\n",
            "    step = 3\n",
            "    \n",
            "    while True:\n",
            "        left = 2 * idx + 1\n",
            "        right = 2 * idx + 2\n",
            "        smallest = idx\n",
            "        \n",
            "        print(f\"{step}. Check heap[{idx}]={heap[idx]}\")\n",
            "        \n",
            "        if left < n and heap[left] < heap[smallest]:\n",
            "            smallest = left\n",
            "            print(f\"   → Left child heap[{left}]={heap[left]} is smaller\")\n",
            "        \n",
            "        if right < n and heap[right] < heap[smallest]:\n",
            "            smallest = right\n",
            "            print(f\"   → Right child heap[{right}]={heap[right]} is smaller\")\n",
            "        \n",
            "        if smallest != idx:\n",
            "            print(f\"   → Swap heap[{idx}] with heap[{smallest}]\")\n",
            "            heap[idx], heap[smallest] = heap[smallest], heap[idx]\n",
            "            print(f\"   → Result: {heap}\")\n",
            "            idx = smallest\n",
            "            step += 1\n",
            "        else:\n",
            "            print(f\"   → Stop! Heap property satisfied\")\n",
            "            break\n",
            "    \n",
            "    return min_val\n\n",
            "# Demo\n",
            "print(\"=== Manual Extract-Min Demo ===\")\n",
            "heap = [1, 3, 2, 7, 5, 4, 8]\n",
            "print(f\"Initial heap: {heap}\\n\")\n",
            "visualize_heap(heap.copy(), \"Before extract-min\")\n\n",
            "extracted = manual_heap_extract_min(heap)\n",
            "print(f\"\\nExtracted: {extracted}\")\n",
            "print(f\"Final heap: {heap}\")\n",
            "visualize_heap(heap, \"After extract-min\")"
        ]
    },
    {
        "cell_type": "markdown",
        "metadata": {},
        "source": [
            "## 2.5 Performance: heapq vs Sorted List\n\n"
            "**Comparison:**\n"
            "- **heapq:** O(log n) insert, O(log n) extract\n"
            "- **Sorted list:** O(n) insert, O(1) extract\n\n"
            "เมื่อไหร่ควรใช้อันไหน?"
        ]
    },
    {
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": [
            "import time\n",
            "import heapq\n\n",
            "def benchmark_heap_vs_sorted(sizes):\n",
            "    \"\"\"Benchmark heap vs sorted list\"\"\"\n",
            "    import random\n",
            "    \n",
            "    heap_times = []\n",
            "    sorted_times = []\n",
            "    \n",
            "    for size in sizes:\n",
            "        data = [random.randint(1, 10000) for _ in range(size)]\n",
            "        \n",
            "        # Heap approach\n",
            "        start = time.time()\n",
            "        heap = []\n",
            "        for val in data:\n",
            "            heapq.heappush(heap, val)\n",
            "        for _ in range(size):\n",
            "            heapq.heappop(heap)\n",
            "        heap_times.append(time.time() - start)\n",
            "        \n",
            "        # Sorted list approach\n",
            "        start = time.time()\n",
            "        sorted_list = []\n",
            "        for val in data:\n",
            "            # Insert while maintaining sorted order\n",
            "            import bisect\n",
            "            bisect.insort(sorted_list, val)\n",
            "        for _ in range(size):\n",
            "            sorted_list.pop(0)\n",
            "        sorted_times.append(time.time() - start)\n",
            "    \n",
            "    return heap_times, sorted_times\n\n",
            "sizes = [100, 500, 1000, 2000, 3000]\n",
            "heap_times, sorted_times = benchmark_heap_vs_sorted(sizes)\n\n",
            "# Visualization\n",
            "plt.figure(figsize=(12, 6))\n",
            "plt.plot(sizes, heap_times, 'o-', label='Heap (heapq)', linewidth=2, markersize=8, color='blue')\n",
            "plt.plot(sizes, sorted_times, 's-', label='Sorted List (bisect)', linewidth=2, markersize=8, color='red')\n",
            "plt.xlabel('ขนาดข้อมูล (n)', fontsize=12)\n",
            "plt.ylabel('เวลา (วินาที)', fontsize=12)\n",
            "plt.title('Performance: Heap vs Sorted List', fontsize=14, fontweight='bold')\n",
            "plt.legend(fontsize=11)\n",
            "plt.grid(True, alpha=0.3)\n",
            "plt.tight_layout()\n",
            "plt.show()\n\n",
            "print(\"\\n✓ Heap เร็วกว่าอย่างชัดเจนเมื่อข้อมูลเยอะ!\")\n",
            "print(f\"✓ ที่ n=3000: Heap เร็วกว่า {sorted_times[-1]/heap_times[-1]:.1f}x\")"
        ]
    }
]

# Insert after Part 2 header
nb['cells'][part2_idx+1:part2_idx+1] = new_cells

with open('PriorityQueue_Tutorial.ipynb', 'w', encoding='utf-8') as f:
    json.dump(nb, f, ensure_ascii=False, indent=1)

print(f"Added {len(new_cells)} cells for Part 2 enhancements")
print(f"Total cells: {len(nb['cells'])}")
print("\nNext: Run enhance_priorityqueue_part3.py for advanced applications")
