"""Enhance PriorityQueue Tutorial - Process Scheduling Case Study"""
import json

with open('PriorityQueue_Tutorial.ipynb', 'r', encoding='utf-8') as f:
    nb = json.load(f)

# Find Summary position to insert before it
summary_idx = None
for i, cell in enumerate(nb['cells']):
    if cell.get('cell_type') == 'markdown' and '# Summary' in ''.join(cell.get('source', [])):
        summary_idx = i
        break

if summary_idx is None:
    print("ERROR: Could not find Summary")
    exit(1)

new_cells = [
    {
        "cell_type": "markdown",
        "metadata": {},
        "source": [
            "---\n# Part 4: Case Study - Process Scheduling\n---"
        ]
    },
    {
        "cell_type": "markdown",
        "metadata": {},
        "source": [
            "## 4.1 OS Process Scheduling with Priority\n\n"
            "**Problem:**\n"
            "- OS มี multiple processes รอ CPU\n"
            "- แต่ละ process มี priority ต่างกัน\n"
            "- Process priority สูง ควรได้ CPU ก่อน\n\n"
            "**Priority Levels:**\n"
            "- **0-19:** Real-time (urgent)\n"
            "- **20-39:** High priority (important)\n"
            "- **40-59:** Normal priority\n"
            "- **60-99:** Low priority (background)\n\n"
            "**Challenge:**\n"
            "- Priority Inversion\n"
            "- Starvation (low priority process ไม่มีวันได้ทำงาน)\n"
            "- Aging (เพิ่ม priority เมื่อรอนาน)"
        ]
    },
    {
        "cell_type": "markdown",
        "metadata": {},
        "source": [
            "## 4.2 Process Class"
        ]
    },
    {
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": [
            "import heapq\n",
            "import time\n",
            "from dataclasses import dataclass\n",
            "from typing import List\n\n",
            "@dataclass\n",
            "class Process:\n",
            "    \"\"\"Represents an OS process\"\"\"\n",
            "    pid: int                    # Process ID\n",
            "    name: str                   # Process name\n",
            "    priority: int               # Priority (0=highest, 99=lowest)\n",
            "    burst_time: int             # CPU time needed (ms)\n",
            "    arrival_time: float         # When process arrived\n",
            "    wait_time: float = 0.0      # How long waited\n",
            "    \n",
            "    def __lt__(self, other):\n",
            "        \"\"\"For heap comparison: lower priority value = higher priority\"\"\"\n",
            "        # Primary: priority\n",
            "        if self.priority != other.priority:\n",
            "            return self.priority < other.priority\n",
            "        # Secondary: arrival time (FCFS for same priority)\n",
            "        return self.arrival_time < other.arrival_time\n",
            "    \n",
            "    def __repr__(self):\n",
            "        return f\"P{self.pid}({self.name}, pri={self.priority}, burst={self.burst_time}ms)\"\n\n",
            "# Test\n",
            "p1 = Process(1, \"VideoPlayer\", 10, 100, time.time())\n",
            "p2 = Process(2, \"EmailSync\", 50, 200, time.time())\n",
            "p3 = Process(3, \"SystemUpdate\", 80, 150, time.time())\n\n",
            "print(\"Process comparison (for heap):\")\n",
            "print(f\"  {p1} < {p2}: {p1 < p2}  (10 < 50: True)\")\n",
            "print(f\"  {p2} < {p3}: {p2 < p3}  (50 < 80: True)\")\n",
            "print(f\"\\n✓ Lower priority value = Higher priority\")"
        ]
    },
    {
        "cell_type": "markdown",
        "metadata": {},
        "source": [
            "## 4.3 Priority Scheduler (Basic)\n\n"
            "**Simple Priority Scheduling:**\n"
            "- ใช้ min-heap (lower value = higher priority)\n"
            "- เลือก process priority สูงสุดทำก่อน\n"
            "- ไม่มี preemption (non-preemptive)"
        ]
    },
    {
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": [
            "class BasicPriorityScheduler:\n",
            "    \"\"\"Basic non-preemptive priority scheduler\"\"\"\n",
            "    \n",
            "    def __init__(self):\n",
            "        self.ready_queue = []  # Min-heap\n",
            "        self.completed = []\n",
            "        self.current_time = 0\n",
            "    \n",
            "    def add_process(self, process: Process):\n",
            "        \"\"\"Add process to ready queue\"\"\"\n",
            "        heapq.heappush(self.ready_queue, process)\n",
            "        print(f\"[{self.current_time:4.0f}ms] Added: {process}\")\n",
            "    \n",
            "    def run(self):\n",
            "        \"\"\"Run all processes\"\"\"\n",
            "        print(f\"\\n{'='*70}\")\n",
            "        print(\"SCHEDULER START\")\n",
            "        print(f\"{'='*70}\\n\")\n",
            "        \n",
            "        while self.ready_queue:\n",
            "            # Get highest priority process\n",
            "            process = heapq.heappop(self.ready_queue)\n",
            "            \n",
            "            # Calculate wait time\n",
            "            process.wait_time = self.current_time - process.arrival_time\n",
            "            \n",
            "            print(f\"[{self.current_time:4.0f}ms] EXECUTE: {process.name} \"\n",
            "                  f\"(PID={process.pid}, Priority={process.priority}, \"\n",
            "                  f\"Burst={process.burst_time}ms, Waited={process.wait_time:.0f}ms)\")\n",
            "            \n",
            "            # Execute process (simulate)\n",
            "            self.current_time += process.burst_time\n",
            "            \n",
            "            print(f\"[{self.current_time:4.0f}ms] COMPLETE: {process.name}\\n\")\n",
            "            \n",
            "            self.completed.append(process)\n",
            "        \n",
            "        self._print_statistics()\n",
            "    \n",
            "    def _print_statistics(self):\n",
            "        \"\"\"Print scheduling statistics\"\"\"\n",
            "        print(f\"{'='*70}\")\n",
            "        print(\"STATISTICS\")\n",
            "        print(f\"{'='*70}\")\n",
            "        \n",
            "        total_wait = sum(p.wait_time for p in self.completed)\n",
            "        avg_wait = total_wait / len(self.completed)\n",
            "        total_turnaround = sum(p.wait_time + p.burst_time for p in self.completed)\n",
            "        avg_turnaround = total_turnaround / len(self.completed)\n",
            "        \n",
            "        print(f\"\\nTotal processes: {len(self.completed)}\")\n",
            "        print(f\"Total time: {self.current_time:.0f}ms\")\n",
            "        print(f\"Average wait time: {avg_wait:.1f}ms\")\n",
            "        print(f\"Average turnaround time: {avg_turnaround:.1f}ms\\n\")\n",
            "        \n",
            "        print(\"Process details:\")\n",
            "        print(f\"  {'PID':<5} {'Name':<20} {'Priority':<10} {'Burst':<10} {'Wait':<10} {'Turnaround':<10}\")\n",
            "        print(f\"  {'-'*70}\")\n",
            "        for p in self.completed:\n",
            "            turnaround = p.wait_time + p.burst_time\n",
            "            print(f\"  {p.pid:<5} {p.name:<20} {p.priority:<10} {p.burst_time:<10} \"\n",
            "                  f\"{p.wait_time:<10.0f} {turnaround:<10.0f}\")\n\n",
            "# Demo\n",
            "print(\"=== Basic Priority Scheduler Demo ===\")\n",
            "scheduler = BasicPriorityScheduler()\n\n",
            "# Add processes at different times\n",
            "processes = [\n",
            "    Process(1, \"SystemKernel\", 5, 50, 0),          # High priority\n",
            "    Process(2, \"VideoPlayer\", 15, 100, 0),         # Medium-high\n",
            "    Process(3, \"BackgroundSync\", 70, 80, 0),       # Low\n",
            "    Process(4, \"WebBrowser\", 25, 120, 0),          # Medium\n",
            "    Process(5, \"FileIndexing\", 90, 60, 0),         # Very low\n",
            "    Process(6, \"NetworkDriver\", 8, 40, 0),         # High\n",
            "]\n\n",
            "for p in processes:\n",
            "    scheduler.add_process(p)\n\n",
            "scheduler.run()"
        ]
    },
    {
        "cell_type": "markdown",
        "metadata": {},
        "source": [
            "## 4.4 Aging Mechanism (Prevent Starvation)\n\n"
            "**Problem: Starvation**\n"
            "- Low priority process รอนานเกินไป\n"
            "- High priority process มาเรื่อยๆ\n"
            "- Low priority ไม่มีวันได้ทำงาน!\n\n"
            "**Solution: Aging**\n"
            "- ทุก time quantum (เช่น 100ms):\n"
            "  - เพิ่ม priority ของ process ที่รออยู่\n"
            "  - (ลด priority value → higher priority)\n"
            "- ทำให้ process ที่รอนานมี priority สูงขึ้นเรื่อยๆ"
        ]
    },
    {
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": [
            "class AgingPriorityScheduler:\n",
            "    \"\"\"Priority scheduler with aging to prevent starvation\"\"\"\n",
            "    \n",
            "    def __init__(self, aging_threshold=100, aging_boost=5):\n",
            "        self.ready_queue = []\n",
            "        self.completed = []\n",
            "        self.current_time = 0\n",
            "        self.aging_threshold = aging_threshold  # Age every N ms\n",
            "        self.aging_boost = aging_boost          # Priority boost amount\n",
            "    \n",
            "    def add_process(self, process: Process):\n",
            "        \"\"\"Add process to ready queue\"\"\"\n",
            "        heapq.heappush(self.ready_queue, process)\n",
            "        print(f\"[{self.current_time:4.0f}ms] Added: {process.name} (pri={process.priority})\")\n",
            "    \n",
            "    def apply_aging(self):\n",
            "        \"\"\"Apply aging to waiting processes\"\"\"\n",
            "        aged_processes = []\n",
            "        \n",
            "        while self.ready_queue:\n",
            "            p = heapq.heappop(self.ready_queue)\n",
            "            \n",
            "            # Calculate wait time\n",
            "            wait = self.current_time - p.arrival_time\n",
            "            \n",
            "            # Apply aging if waited long enough\n",
            "            if wait >= self.aging_threshold:\n",
            "                old_pri = p.priority\n",
            "                p.priority = max(0, p.priority - self.aging_boost)  # Boost priority\n",
            "                if old_pri != p.priority:\n",
            "                    print(f\"[{self.current_time:4.0f}ms] AGING: {p.name} priority \"\n",
            "                          f\"{old_pri} → {p.priority} (waited {wait:.0f}ms)\")\n",
            "            \n",
            "            aged_processes.append(p)\n",
            "        \n",
            "        # Rebuild heap\n",
            "        for p in aged_processes:\n",
            "            heapq.heappush(self.ready_queue, p)\n",
            "    \n",
            "    def run(self):\n",
            "        \"\"\"Run all processes with aging\"\"\"\n",
            "        print(f\"\\n{'='*70}\")\n",
            "        print(\"AGING SCHEDULER START\")\n",
            "        print(f\"Aging threshold: {self.aging_threshold}ms, Boost: {self.aging_boost}\")\n",
            "        print(f\"{'='*70}\\n\")\n",
            "        \n",
            "        while self.ready_queue:\n",
            "            # Apply aging\n",
            "            self.apply_aging()\n",
            "            \n",
            "            # Get highest priority process\n",
            "            process = heapq.heappop(self.ready_queue)\n",
            "            \n",
            "            process.wait_time = self.current_time - process.arrival_time\n",
            "            \n",
            "            print(f\"\\n[{self.current_time:4.0f}ms] EXECUTE: {process.name} \"\n",
            "                  f\"(PID={process.pid}, Priority={process.priority}, \"\n",
            "                  f\"Burst={process.burst_time}ms, Waited={process.wait_time:.0f}ms)\")\n",
            "            \n",
            "            # Execute\n",
            "            self.current_time += process.burst_time\n",
            "            \n",
            "            print(f\"[{self.current_time:4.0f}ms] COMPLETE: {process.name}\")\n",
            "            \n",
            "            self.completed.append(process)\n",
            "        \n",
            "        self._print_statistics()\n",
            "    \n",
            "    def _print_statistics(self):\n",
            "        \"\"\"Print statistics\"\"\"\n",
            "        print(f\"\\n{'='*70}\")\n",
            "        print(\"STATISTICS\")\n",
            "        print(f\"{'='*70}\")\n",
            "        \n",
            "        total_wait = sum(p.wait_time for p in self.completed)\n",
            "        avg_wait = total_wait / len(self.completed)\n",
            "        \n",
            "        print(f\"\\nAverage wait time: {avg_wait:.1f}ms\")\n",
            "        print(f\"\\nWait times by process:\")\n",
            "        for p in sorted(self.completed, key=lambda x: x.pid):\n",
            "            print(f\"  {p.name:<20}: {p.wait_time:6.0f}ms\")\n\n",
            "# Demo\n",
            "print(\"\\n=== Aging Scheduler Demo ===\")\n",
            "print(\"Scenario: Low priority process arrives first, then high priority processes\\n\")\n\n",
            "scheduler = AgingPriorityScheduler(aging_threshold=100, aging_boost=10)\n\n",
            "# Low priority arrives first\n",
            "scheduler.add_process(Process(1, \"BackgroundTask\", 80, 200, 0))\n",
            "scheduler.add_process(Process(2, \"IndexingService\", 85, 150, 0))\n\n",
            "# High priority arrives later (but scheduler hasn't started)\n",
            "scheduler.add_process(Process(3, \"UrgentKernel\", 10, 50, 0))\n",
            "scheduler.add_process(Process(4, \"VideoStream\", 15, 80, 0))\n",
            "scheduler.add_process(Process(5, \"NetworkIO\", 12, 60, 0))\n\n",
            "scheduler.run()\n\n",
            "print(\"\\n✓ Aging ทำให้ low priority process ไม่ถูก starve!\")\n",
            "print(\"✓ Process ที่รอนานจะได้ priority boost\")"
        ]
    },
    {
        "cell_type": "markdown",
        "metadata": {},
        "source": [
            "## 4.5 Multi-Level Feedback Queue (Advanced)\n\n"
            "**MLFQ** = Multiple priority queues with feedback\n\n"
            "**Structure:**\n"
            "- Queue 0: Priority 0-19 (highest, shortest quantum)\n"
            "- Queue 1: Priority 20-39 (medium)\n"
            "- Queue 2: Priority 40-59 (normal)\n"
            "- Queue 3: Priority 60-99 (low, longest quantum)\n\n"
            "**Rules:**\n"
            "1. Process เริ่มที่ queue ตาม priority\n"
            "2. ถ้าใช้ CPU เต็ม quantum → ย้ายไป lower queue\n"
            "3. ถ้า I/O หรือ wait → คงที่หรือย้ายไป higher queue\n"
            "4. เลือกจาก highest queue ที่มี process\n\n"
            "**Benefits:**\n"
            "- Interactive processes: สั้น → อยู่ high queue\n"
            "- CPU-bound processes: ยาว → ย้ายไป low queue\n"
            "- Fair และ responsive!"
        ]
    },
    {
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": [
            "class MLFQScheduler:\n",
            "    \"\"\"Multi-Level Feedback Queue Scheduler\"\"\"\n",
            "    \n",
            "    def __init__(self):\n",
            "        # 4 queues with different quantums\n",
            "        self.queues = [\n",
            "            [],  # Queue 0: Priority 0-19, quantum=20ms\n",
            "            [],  # Queue 1: Priority 20-39, quantum=40ms\n",
            "            [],  # Queue 2: Priority 40-59, quantum=60ms\n",
            "            []   # Queue 3: Priority 60-99, quantum=80ms\n",
            "        ]\n",
            "        self.quantums = [20, 40, 60, 80]\n",
            "        self.completed = []\n",
            "        self.current_time = 0\n",
            "    \n",
            "    def get_queue_level(self, priority):\n",
            "        \"\"\"Determine queue level from priority\"\"\"\n",
            "        if priority < 20:\n",
            "            return 0\n",
            "        elif priority < 40:\n",
            "            return 1\n",
            "        elif priority < 60:\n",
            "            return 2\n",
            "        else:\n",
            "            return 3\n",
            "    \n",
            "    def add_process(self, process: Process):\n",
            "        \"\"\"Add process to appropriate queue\"\"\"\n",
            "        level = self.get_queue_level(process.priority)\n",
            "        heapq.heappush(self.queues[level], process)\n",
            "        print(f\"[{self.current_time:4.0f}ms] Added {process.name} to Queue {level} \"\n",
            "              f\"(pri={process.priority})\")\n",
            "    \n",
            "    def get_next_process(self):\n",
            "        \"\"\"Get process from highest non-empty queue\"\"\"\n",
            "        for level, queue in enumerate(self.queues):\n",
            "            if queue:\n",
            "                return level, heapq.heappop(queue)\n",
            "        return None, None\n",
            "    \n",
            "    def run(self):\n",
            "        \"\"\"Run MLFQ scheduler\"\"\"\n",
            "        print(f\"\\n{'='*70}\")\n",
            "        print(\"MULTI-LEVEL FEEDBACK QUEUE SCHEDULER\")\n",
            "        print(f\"{'='*70}\\n\")\n",
            "        \n",
            "        while any(q for q in self.queues):\n",
            "            level, process = self.get_next_process()\n",
            "            \n",
            "            if process is None:\n",
            "                break\n",
            "            \n",
            "            quantum = self.quantums[level]\n",
            "            process.wait_time = self.current_time - process.arrival_time\n",
            "            \n",
            "            print(f\"\\n[{self.current_time:4.0f}ms] EXECUTE: {process.name} from Queue {level}\")\n",
            "            print(f\"         Priority={process.priority}, Burst={process.burst_time}ms, \"\n",
            "                  f\"Quantum={quantum}ms\")\n",
            "            \n",
            "            # Execute for quantum or until complete\n",
            "            exec_time = min(quantum, process.burst_time)\n",
            "            self.current_time += exec_time\n",
            "            process.burst_time -= exec_time\n",
            "            \n",
            "            if process.burst_time > 0:\n",
            "                # Not finished → move to lower queue\n",
            "                new_level = min(3, level + 1)\n",
            "                print(f\"[{self.current_time:4.0f}ms] PREEMPT: {process.name} \"\n",
            "                      f\"(remaining={process.burst_time}ms) → Queue {new_level}\")\n",
            "                heapq.heappush(self.queues[new_level], process)\n",
            "            else:\n",
            "                # Finished\n",
            "                print(f\"[{self.current_time:4.0f}ms] COMPLETE: {process.name}\")\n",
            "                self.completed.append(process)\n",
            "        \n",
            "        self._print_statistics()\n",
            "    \n",
            "    def _print_statistics(self):\n",
            "        print(f\"\\n{'='*70}\")\n",
            "        print(\"STATISTICS\")\n",
            "        print(f\"{'='*70}\")\n",
            "        avg_wait = sum(p.wait_time for p in self.completed) / len(self.completed)\n",
            "        print(f\"\\nAverage wait time: {avg_wait:.1f}ms\")\n",
            "        print(f\"Total time: {self.current_time:.0f}ms\")\n\n",
            "# Demo\n",
            "print(\"\\n=== MLFQ Scheduler Demo ===\")\n",
            "scheduler = MLFQScheduler()\n\n",
            "# Mix of priorities and burst times\n",
            "processes = [\n",
            "    Process(1, \"InteractiveUI\", 10, 30, 0),        # High pri, short burst\n",
            "    Process(2, \"VideoRender\", 25, 150, 0),         # Medium pri, long burst\n",
            "    Process(3, \"BackgroundSync\", 70, 120, 0),      # Low pri\n",
            "    Process(4, \"NetworkPacket\", 5, 20, 0),         # Very high pri, very short\n",
            "    Process(5, \"FileCompress\", 80, 200, 0),        # Very low pri, very long\n",
            "]\n\n",
            "for p in processes:\n",
            "    scheduler.add_process(p)\n\n",
            "scheduler.run()\n\n",
            "print(\"\\n✓ MLFQ ให้ short interactive process responsive!\")\n",
            "print(\"✓ Long CPU-bound process ย้ายไป lower queue\")\n",
            "print(\"✓ Fair และมีประสิทธิภาพ!\")"
        ]
    },
    {
        "cell_type": "markdown",
        "metadata": {},
        "source": [
            "## 4.6 Visualization: Gantt Chart"
        ]
    },
    {
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": [
            "def visualize_schedule_comparison():\n",
            "    \"\"\"Compare FCFS vs Priority Scheduling\"\"\"\n",
            "    import matplotlib.patches as mpatches\n",
            "    \n",
            "    # Sample processes\n",
            "    processes = [\n",
            "        {'name': 'P1', 'priority': 3, 'burst': 30, 'color': 'lightblue'},\n",
            "        {'name': 'P2', 'priority': 1, 'burst': 20, 'color': 'lightcoral'},\n",
            "        {'name': 'P3', 'priority': 4, 'burst': 40, 'color': 'lightgreen'},\n",
            "        {'name': 'P4', 'priority': 2, 'burst': 25, 'color': 'lightyellow'},\n",
            "    ]\n",
            "    \n",
            "    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(14, 6))\n",
            "    \n",
            "    # FCFS schedule\n",
            "    time = 0\n",
            "    for p in processes:\n",
            "        ax1.barh(0, p['burst'], left=time, color=p['color'], edgecolor='black', linewidth=1.5)\n",
            "        ax1.text(time + p['burst']/2, 0, p['name'], ha='center', va='center',\n",
            "                fontsize=11, fontweight='bold')\n",
            "        time += p['burst']\n",
            "    \n",
            "    ax1.set_xlim(0, time)\n",
            "    ax1.set_ylim(-0.5, 0.5)\n",
            "    ax1.set_yticks([])\n",
            "    ax1.set_xlabel('Time (ms)', fontsize=11)\n",
            "    ax1.set_title('FCFS Scheduling (First-Come-First-Serve)', fontsize=12, fontweight='bold')\n",
            "    ax1.grid(axis='x', alpha=0.3)\n",
            "    \n",
            "    # Priority schedule (sort by priority)\n",
            "    sorted_processes = sorted(processes, key=lambda x: x['priority'])\n",
            "    time = 0\n",
            "    for p in sorted_processes:\n",
            "        ax2.barh(0, p['burst'], left=time, color=p['color'], edgecolor='black', linewidth=1.5)\n",
            "        ax2.text(time + p['burst']/2, 0, p['name'], ha='center', va='center',\n",
            "                fontsize=11, fontweight='bold')\n",
            "        time += p['burst']\n",
            "    \n",
            "    ax2.set_xlim(0, time)\n",
            "    ax2.set_ylim(-0.5, 0.5)\n",
            "    ax2.set_yticks([])\n",
            "    ax2.set_xlabel('Time (ms)', fontsize=11)\n",
            "    ax2.set_title('Priority Scheduling (Lower priority value = Higher priority)',\n",
            "                 fontsize=12, fontweight='bold')\n",
            "    ax2.grid(axis='x', alpha=0.3)\n",
            "    \n",
            "    # Legend\n",
            "    legend_elements = [mpatches.Patch(facecolor=p['color'], edgecolor='black',\n",
            "                                     label=f\"{p['name']} (pri={p['priority']}, {p['burst']}ms)\")\n",
            "                      for p in processes]\n",
            "    fig.legend(handles=legend_elements, loc='upper center', ncol=4,\n",
            "              bbox_to_anchor=(0.5, 0.98), frameon=True, fontsize=10)\n",
            "    \n",
            "    plt.tight_layout(rect=[0, 0, 1, 0.95])\n",
            "    plt.show()\n",
            "    \n",
            "    # Calculate wait times\n",
            "    print(\"\\n=== Wait Time Comparison ===\")\n",
            "    \n",
            "    # FCFS\n",
            "    time = 0\n",
            "    fcfs_wait = 0\n",
            "    print(\"\\nFCFS:\")\n",
            "    for p in processes:\n",
            "        print(f\"  {p['name']}: wait={time}ms\")\n",
            "        fcfs_wait += time\n",
            "        time += p['burst']\n",
            "    fcfs_avg = fcfs_wait / len(processes)\n",
            "    print(f\"  Average wait: {fcfs_avg:.1f}ms\")\n",
            "    \n",
            "    # Priority\n",
            "    time = 0\n",
            "    pri_wait = 0\n",
            "    print(\"\\nPriority Scheduling:\")\n",
            "    for p in sorted_processes:\n",
            "        print(f\"  {p['name']}: wait={time}ms\")\n",
            "        pri_wait += time\n",
            "        time += p['burst']\n",
            "    pri_avg = pri_wait / len(processes)\n",
            "    print(f\"  Average wait: {pri_avg:.1f}ms\")\n",
            "    \n",
            "    print(f\"\\n✓ Priority scheduling average wait: {pri_avg:.1f}ms\")\n",
            "    print(f\"✓ FCFS average wait: {fcfs_avg:.1f}ms\")\n",
            "    print(f\"✓ Improvement: {((fcfs_avg - pri_avg) / fcfs_avg * 100):.1f}%\")\n\n",
            "visualize_schedule_comparison()"
        ]
    },
    {
        "cell_type": "markdown",
        "metadata": {},
        "source": [
            "## 4.7 Key Takeaways\n\n",
            "### Priority Queue ใน Process Scheduling:\n\n",
            "**1. Benefits:**\n"
            "- ✅ Important tasks ทำก่อน\n"
            "- ✅ O(log n) insert/extract → เร็ว\n"
            "- ✅ Flexible priority levels\n\n",
            "**2. Challenges:**\n"
            "- ⚠️ **Starvation:** Low priority อาจไม่ได้ทำงานเลย\n"
            "- ⚠️ **Solution:** Aging mechanism\n\n",
            "**3. Real-world Usage:**\n"
            "- Linux CFS (Completely Fair Scheduler)\n"
            "- Windows Thread Scheduler\n"
            "- Real-time OS (RTOS)\n\n",
            "**4. Implementation:**\n"
            "- Min-heap: Lower priority value = Higher priority\n"
            "- O(log n) operations ทำให้ scalable\n"
            "- Combine กับ aging, MLFQ ได้\n\n",
            "---\n\n",
            "**นี่คือตัวอย่างที่ดีของการใช้ Priority Queue ในระบบจริง!**\n"
            "**OS ทุกตัวใช้ Priority Queue เพื่อจัดการ process scheduling!**\n\n",
            "---"
        ]
    }
]

# Insert before Summary
nb['cells'][summary_idx:summary_idx] = new_cells

with open('PriorityQueue_Tutorial.ipynb', 'w', encoding='utf-8') as f:
    json.dump(nb, f, ensure_ascii=False, indent=1)

print(f"Added {len(new_cells)} cells for Process Scheduling case study")
print(f"Total cells: {len(nb['cells'])}")
print("\nNext: Run enhance_priorityqueue_final.py for best practices and summary")
