"""
Utility functions for creating Data Structure tutorial notebooks
Support: LinkedList, Stack, Queue, PriorityQueue tutorials
"""

import json
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from IPython.display import Image, display
import zlib
import base64


# ==================== PlantUML Rendering ====================

def render_plantuml(uml_code):
    """
    Render PlantUML diagram using online PlantUML server

    Args:
        uml_code (str): PlantUML source code

    Returns:
        IPython.display.Image: Rendered diagram

    Example:
        >>> uml = '''
        ... @startuml
        ... start
        ... :Initialize;
        ... stop
        ... @enduml
        ... '''
        >>> display(render_plantuml(uml))
    """
    # PlantUML encoding alphabet
    plantuml_alphabet = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz-_'

    # Compress and encode
    compressed = zlib.compress(uml_code.encode('utf-8'))[2:-4]

    # Encode to PlantUML format
    encoded = ''
    for b in compressed:
        encoded += plantuml_alphabet[(b >> 4) & 0x3F]
        encoded += plantuml_alphabet[b & 0x3F]

    # Generate URL
    url = f"http://www.plantuml.com/plantuml/png/{encoded}"

    return Image(url=url)


def get_plantuml_style():
    """
    Get standard PlantUML style/theme for all diagrams
    Ensures consistent appearance across all tutorials

    Returns:
        str: PlantUML style configuration
    """
    return """
skinparam backgroundColor #FEFEFE
skinparam defaultFontName Arial
skinparam defaultFontSize 12

skinparam activity {
  BackgroundColor<< Success >> #90EE90
  BackgroundColor<< Failure >> #FFB6C1
  BackgroundColor<< Process >> #ADD8E6
  BackgroundColor<< Decision >> #FFE4B5
  BorderColor #2F4F4F
  FontSize 11
  FontName Arial
}

skinparam note {
  BackgroundColor #FFFACD
  BorderColor #DAA520
}
"""


# ==================== Notebook Creation ====================

def create_base_notebook(title, description, tutorial_type="general"):
    """
    Create base notebook structure following existing pattern

    Args:
        title (str): Tutorial title (Thai)
        description (str): Tutorial description (Thai)
        tutorial_type (str): Type of tutorial (linkedlist, stack, queue, priorityqueue)

    Returns:
        dict: Jupyter notebook JSON structure
    """
    # Determine imports based on tutorial type
    imports = [
        "# นำเข้า libraries ที่จำเป็น\n",
        "import numpy as np\n",
        "import matplotlib.pyplot as plt\n",
        "import matplotlib.patches as patches\n",
        "import time\n",
        "import sys\n"
    ]

    if tutorial_type in ["linkedlist", "stack", "queue"]:
        imports.append("from collections import deque\n")

    if tutorial_type == "priorityqueue":
        imports.append("import heapq\n")
        imports.append("from collections import Counter\n")

    imports.extend([
        "import pandas as pd\n",
        "from IPython.display import Image, display\n",
        "\n",
        "# ตั้งค่าสไตล์กราฟ\n",
        "plt.style.use('seaborn-v0_8-darkgrid')\n",
        "plt.rcParams['font.size'] = 10\n",
        "plt.rcParams['figure.figsize'] = (12, 6)\n",
        "\n",
        "print('✓ Libraries imported successfully!')"
    ])

    return {
        "cells": [
            {
                "cell_type": "markdown",
                "metadata": {},
                "source": [f"# {title}\n\n{description}"]
            },
            {
                "cell_type": "code",
                "execution_count": None,
                "metadata": {},
                "outputs": [],
                "source": imports
            }
        ],
        "metadata": {
            "kernelspec": {
                "display_name": "Python 3",
                "language": "python",
                "name": "python3"
            },
            "language_info": {
                "codemirror_mode": {
                    "name": "ipython",
                    "version": 3
                },
                "file_extension": ".py",
                "mimetype": "text/x-python",
                "name": "python",
                "nbconvert_exporter": "python",
                "pygments_lexer": "ipython3",
                "version": "3.12.0"
            }
        },
        "nbformat": 4,
        "nbformat_minor": 4
    }


def save_notebook(nb, filename):
    """
    Save notebook to file with proper encoding

    Args:
        nb (dict): Notebook JSON structure
        filename (str): Output filename
    """
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(nb, f, ensure_ascii=False, indent=1)


def load_notebook(filename):
    """
    Load notebook from file

    Args:
        filename (str): Input filename

    Returns:
        dict: Notebook JSON structure
    """
    with open(filename, 'r', encoding='utf-8') as f:
        return json.load(f)


# ==================== Cell Creation Helpers ====================

def create_markdown_cell(content):
    """
    Create markdown cell

    Args:
        content (str or list): Markdown content

    Returns:
        dict: Cell structure
    """
    if isinstance(content, str):
        content = [content]

    return {
        "cell_type": "markdown",
        "metadata": {},
        "source": content
    }


def create_code_cell(code):
    """
    Create code cell

    Args:
        code (str or list): Python code

    Returns:
        dict: Cell structure
    """
    if isinstance(code, str):
        code = [code]

    return {
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": code
    }


def create_section_header(title, level=2):
    """
    Create section header cell

    Args:
        title (str): Section title (Thai)
        level (int): Header level (2 for ##, 3 for ###, etc.)

    Returns:
        dict: Markdown cell with header
    """
    prefix = "#" * level
    return create_markdown_cell(f"{prefix} {title}")


# ==================== Performance Benchmark Template ====================

def create_performance_benchmark_cell(title, benchmark_code, xlabel="ขนาดข้อมูล (n)", ylabel="เวลา (วินาที)"):
    """
    Create standardized performance benchmark cell with visualization

    Args:
        title (str): Chart title (Thai)
        benchmark_code (str): Benchmarking code (should define times_method1, times_method2, sizes)
        xlabel (str): X-axis label
        ylabel (str): Y-axis label

    Returns:
        dict: Code cell with benchmark and visualization
    """
    code = f"""import time
import matplotlib.pyplot as plt

{benchmark_code}

# Visualization
plt.figure(figsize=(12, 6))
plt.plot(sizes, times_method1, 'o-', label='Method 1', linewidth=2, markersize=8, color='coral')
plt.plot(sizes, times_method2, 's-', label='Method 2', linewidth=2, markersize=8, color='lightblue')
plt.xlabel('{xlabel}', fontsize=12)
plt.ylabel('{ylabel}', fontsize=12)
plt.title('{title}', fontsize=14, fontweight='bold')
plt.legend(fontsize=11)
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()

# Analysis
if times_method1[-1] < times_method2[-1]:
    ratio = times_method2[-1] / times_method1[-1]
    print(f"ที่ n={{sizes[-1]}}, Method 1 เร็วกว่า Method 2 ประมาณ {{ratio:.2f}} เท่า")
else:
    ratio = times_method1[-1] / times_method2[-1]
    print(f"ที่ n={{sizes[-1]}}, Method 2 เร็วกว่า Method 1 ประมาณ {{ratio:.2f}} เท่า")
"""

    return create_code_cell(code)


def create_memory_comparison_cell(title, data_structures, sizes_list):
    """
    Create memory usage comparison cell

    Args:
        title (str): Chart title (Thai)
        data_structures (list): List of data structure names
        sizes_list (list): List of memory sizes corresponding to each DS

    Returns:
        dict: Code cell with memory comparison visualization
    """
    code = f"""import matplotlib.pyplot as plt

# Data
ds_names = {data_structures}
memory_sizes = {sizes_list}

# Visualization
plt.figure(figsize=(10, 6))
colors = ['coral', 'lightblue', 'lightgreen', 'lightyellow', 'lightcoral']
plt.bar(ds_names, memory_sizes, color=colors[:len(ds_names)])
plt.ylabel('Memory (bytes)', fontsize=12)
plt.xlabel('Data Structure', fontsize=12)
plt.title('{title}', fontsize=14, fontweight='bold')
plt.grid(True, alpha=0.3, axis='y')
plt.tight_layout()
plt.show()

# Print values
for name, size in zip(ds_names, memory_sizes):
    print(f"{{name:15}} {{size:8,}} bytes")
"""

    return create_code_cell(code)


# ==================== PlantUML Cell Helpers ====================

def create_plantuml_cell(diagram_title, puml_file_path, description=""):
    """
    Create cells for PlantUML diagram display

    Args:
        diagram_title (str): Diagram title (Thai)
        puml_file_path (str): Path to .puml file (relative to notebook)
        description (str): Optional description (Thai)

    Returns:
        list: List of cells (header + code + optional description)
    """
    cells = []

    # Header
    cells.append(create_markdown_cell(f"### {diagram_title}"))

    # Description if provided
    if description:
        cells.append(create_markdown_cell(description))

    # Code to render PlantUML
    code = f"""# อ่านและแสดง PlantUML diagram
with open('{puml_file_path}', 'r', encoding='utf-8') as f:
    uml_code = f.read()

# แสดง PlantUML source (สำหรับอ้างอิง)
print("PlantUML Source:")
print("=" * 50)
print(uml_code)
print("=" * 50)

# Render diagram
from tutorial_utils import render_plantuml
display(render_plantuml(uml_code))
"""

    cells.append(create_code_cell(code))

    return cells


# ==================== Common Patterns ====================

def create_time_complexity_table(operations, complexities):
    """
    Create time complexity comparison table using pandas

    Args:
        operations (list): List of operations
        complexities (dict): Dict mapping data structure name to list of complexities

    Returns:
        dict: Code cell with pandas DataFrame

    Example:
        operations = ['Access', 'Search', 'Insert', 'Delete']
        complexities = {
            'Array': ['O(1)', 'O(n)', 'O(n)', 'O(n)'],
            'LinkedList': ['O(n)', 'O(n)', 'O(1)', 'O(1)']
        }
    """
    code = f"""import pandas as pd

# สร้างตาราง Time Complexity
data = {{'Operation': {operations}}}

# เพิ่มข้อมูล complexity ของแต่ละโครงสร้าง
"""

    for ds_name, values in complexities.items():
        code += f"data['{ds_name}'] = {values}\n"

    code += """
df = pd.DataFrame(data)
print("Time Complexity Comparison:\\n")
print(df.to_string(index=False))
"""

    return create_code_cell(code)


# ==================== Best Practices Section ====================

def create_best_practices_cells():
    """
    Create standard best practices section cells

    Returns:
        list: List of cells for best practices section
    """
    return [
        create_markdown_cell("## Best Practices และข้อควรระวัง"),
        create_markdown_cell("""### ✅ สิ่งที่ควรทำ (DO):

1. **เลือก Data Structure ที่เหมาะสมกับงาน**
   - พิจารณา Time Complexity ของ operations ที่ใช้บ่อย
   - คิดถึง Memory usage และ Cache locality

2. **ใช้ Built-in Collections เมื่อเหมาะสม**
   - `collections.deque` สำหรับ Stack/Queue
   - `heapq` สำหรับ Priority Queue
   - Optimized และ well-tested

3. **ทำความเข้าใจ Trade-offs**
   - เร็ว vs ใช้ memory น้อย
   - Simple vs Flexible
   - Cache-friendly vs Memory-efficient
"""),
        create_markdown_cell("""### ❌ สิ่งที่ไม่ควรทำ (DON'T):

1. **อย่าใช้ list เป็น Queue**
   - `list.pop(0)` เป็น O(n) - ช้ามาก!
   - ใช้ `collections.deque` แทน - O(1)

2. **อย่า Premature Optimization**
   - เขียนให้ถูกต้องก่อน แล้วค่อย optimize
   - Profile ก่อน optimize - อย่าเดา

3. **อย่าลืม Edge Cases**
   - Empty data structure
   - Single element
   - Maximum capacity (ถ้ามี)
""")
    ]


# ==================== Example Usage ====================

if __name__ == "__main__":
    # Example: Create a simple notebook
    nb = create_base_notebook(
        title="บทเรียน: Stack (สแตก)",
        description="เรียนรู้เกี่ยวกับ Stack - โครงสร้างข้อมูลแบบ LIFO (Last-In-First-Out)",
        tutorial_type="stack"
    )

    # Add some cells
    nb['cells'].append(create_section_header("Introduction"))
    nb['cells'].append(create_markdown_cell("Stack เป็นโครงสร้างข้อมูลที่ทำงานแบบ LIFO..."))

    # Save
    save_notebook(nb, "Stack_Tutorial.ipynb")
    print("Created Stack_Tutorial.ipynb")
