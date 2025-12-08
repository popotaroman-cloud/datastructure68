"""
Add LinkedList Advanced (Part 3 - Level 3)
Advanced algorithms: Reverse, Cycle Detection, Merge Lists, LRU Cache
"""
import json

with open('LinkedList_Tutorial.ipynb', 'r', encoding='utf-8') as f:
    nb = json.load(f)

new_cells = [
    {"cell_type": "markdown", "metadata": {}, "source": ["---\n# Part 3: LEVEL 3 - ADVANCED (ขั้นสูง)\n\n## Advanced Algorithms with Linked Lists"]},
    {"cell_type": "markdown", "metadata": {}, "source": ["## 3.1 Reverse Linked List"]},
    {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": ["def reverse_linked_list(head):\n    \"\"\"\n    Reverse linked list iteratively\n    Time: O(n), Space: O(1)\n    \"\"\"\n    prev = None\n    current = head\n    \n    while current:\n        next_node = current.next\n        current.next = prev\n        prev = current\n        current = next_node\n    \n    return prev\n\nprint(\"✓ Reverse: O(n) time, O(1) space\")"]},
    {"cell_type": "markdown", "metadata": {}, "source": ["## 3.2 Cycle Detection (Floyd's Algorithm)"]},
    {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": ["def has_cycle(head):\n    \"\"\"\n    Floyd's Cycle Detection (Tortoise & Hare)\n    Time: O(n), Space: O(1)\n    \"\"\"\n    if not head:\n        return False\n    \n    slow = fast = head\n    \n    while fast and fast.next:\n        slow = slow.next\n        fast = fast.next.next\n        \n        if slow == fast:\n            return True\n    \n    return False\n\nprint(\"✓ Floyd's Algorithm: O(n) time, O(1) space\")"]},
    {"cell_type": "markdown", "metadata": {}, "source": ["## 3.3 Merge Two Sorted Lists"]},
    {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": ["def merge_sorted_lists(l1, l2):\n    \"\"\"\n    Merge two sorted linked lists\n    Time: O(n+m), Space: O(1)\n    \"\"\"\n    dummy = Node(0)\n    current = dummy\n    \n    while l1 and l2:\n        if l1.data <= l2.data:\n            current.next = l1\n            l1 = l1.next\n        else:\n            current.next = l2\n            l2 = l2.next\n        current = current.next\n    \n    current.next = l1 or l2\n    return dummy.next\n\nprint(\"✓ Merge: O(n+m) time\")"]},
    {"cell_type": "markdown", "metadata": {}, "source": ["## 3.4 LRU Cache Implementation (Full)"]},
    {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": ["class DLLNode:\n    def __init__(self, key, value):\n        self.key = key\n        self.value = value\n        self.prev = None\n        self.next = None\n\nclass LRUCacheFull:\n    \"\"\"\n    LRU Cache with Doubly Linked List + HashMap\n    Both get() and put() are O(1)\n    \"\"\"\n    def __init__(self, capacity):\n        self.capacity = capacity\n        self.cache = {}  # key -> node\n        self.head = DLLNode(0, 0)  # dummy head\n        self.tail = DLLNode(0, 0)  # dummy tail\n        self.head.next = self.tail\n        self.tail.prev = self.head\n    \n    def _remove(self, node):\n        \"\"\"Remove node from list\"\"\"\n        prev_node = node.prev\n        next_node = node.next\n        prev_node.next = next_node\n        next_node.prev = prev_node\n    \n    def _add_to_head(self, node):\n        \"\"\"Add node right after head\"\"\"\n        node.prev = self.head\n        node.next = self.head.next\n        self.head.next.prev = node\n        self.head.next = node\n    \n    def get(self, key):\n        if key not in self.cache:\n            return -1\n        node = self.cache[key]\n        self._remove(node)\n        self._add_to_head(node)\n        return node.value\n    \n    def put(self, key, value):\n        if key in self.cache:\n            self._remove(self.cache[key])\n        node = DLLNode(key, value)\n        self._add_to_head(node)\n        self.cache[key] = node\n        \n        if len(self.cache) > self.capacity:\n            lru = self.tail.prev\n            self._remove(lru)\n            del self.cache[lru.key]\n\nprint(\"✓ LRU Cache: O(1) get, O(1) put\")"]},
    {"cell_type": "markdown", "metadata": {}, "source": ["## สรุป Part 3: Advanced\n\n### Algorithms:\n1. **Reverse**: O(n) time, O(1) space\n2. **Cycle Detection**: Floyd's Algorithm - O(n) time, O(1) space\n3. **Merge Sorted Lists**: O(n+m) time\n4. **LRU Cache**: O(1) operations with DLL + HashMap\n\n### Applications:\n- Interview problems (LeetCode, HackerRank)\n- System design (caching)\n- Graph algorithms\n\n---\n**Next:** Part 4 - Summary & Exercises"]}
]

nb['cells'].extend(new_cells)

with open('LinkedList_Tutorial.ipynb', 'w', encoding='utf-8') as f:
    json.dump(nb, f, ensure_ascii=False, indent=1)

print(f"Added {len(new_cells)} cells")
print(f"Total cells: {len(nb['cells'])}")
