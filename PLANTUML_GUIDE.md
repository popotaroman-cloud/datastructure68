# 📐 คู่มือการใช้งาน PlantUML ใน Jupyter Notebooks

## 🎯 สารบัญ
1. [PlantUML คืออะไร?](#plantuml-คืออะไร)
2. [วิธีแสดง PlantUML ใน Colab](#วิธีแสดง-plantuml-ใน-colab)
3. [ตัวอย่างการใช้งาน](#ตัวอย่างการใช้งาน)
4. [อัพโหลดไฟล์ .puml ไปยัง Colab](#อัพโหลดไฟล์-puml)

---

## PlantUML คืออะไร?

**PlantUML** = เครื่องมือสร้าง diagrams จาก text

**ตัวอย่าง:**
```plantuml
@startuml
Alice -> Bob: Hello
Bob -> Alice: Hi!
@enduml
```

**ได้ diagram:**
```
Alice ──→ Bob: Hello
Bob ──→ Alice: Hi!
```

**ใน tutorials นี้มี PlantUML diagrams:**
- `LinkedList`: 5 diagrams (Reverse, Cycle Detection, Merge, LRU Cache)
- `Stack`: 5 diagrams (Push/Pop, Infix/Postfix, DFS, Backtracking)
- `Queue`: (ยังไม่มี - สามารถเพิ่มได้)
- `PriorityQueue`: (ยังไม่มี - สามารถเพิ่มได้)

---

## วิธีแสดง PlantUML ใน Colab

### ขั้นตอนที่ 1: เพิ่มฟังก์ชัน render_plantuml

ใน notebook ให้เพิ่ม cell นี้ (ก่อน cell ที่ใช้ PlantUML):

```python
# PlantUML Renderer Function
from IPython.display import Image, display
import zlib

def render_plantuml(uml_code):
    """
    Render PlantUML diagram using online server

    Args:
        uml_code (str): PlantUML code (with @startuml and @enduml)

    Returns:
        IPython.display.Image: Rendered diagram
    """
    # Encode PlantUML code
    compressed = zlib.compress(uml_code.encode('utf-8'))[2:-4]

    # Base64-like encoding for PlantUML
    plantuml_alphabet = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz-_'

    def encode_byte(b):
        return plantuml_alphabet[(b >> 4) & 0x3F] + plantuml_alphabet[b & 0x3F]

    encoded = ''.join(encode_byte(b) for b in compressed)

    # Create URL
    url = f"http://www.plantuml.com/plantuml/png/{encoded}"

    return Image(url=url)

def render_plantuml_from_file(file_path):
    """
    Render PlantUML diagram from .puml file

    Args:
        file_path (str): Path to .puml file

    Returns:
        IPython.display.Image: Rendered diagram
    """
    with open(file_path, 'r', encoding='utf-8') as f:
        uml_code = f.read()
    return render_plantuml(uml_code)

print('✓ PlantUML renderer loaded!')
```

### ขั้นตอนที่ 2: ใช้งาน

**วิธีที่ 1: จาก String (ถ้าไม่มีไฟล์ .puml)**

```python
uml = """
@startuml
start
:Push item to stack;
if (Stack full?) then (yes)
  :Resize array;
else (no)
  :Add to top;
endif
stop
@enduml
"""

display(render_plantuml(uml))
```

**วิธีที่ 2: จากไฟล์ .puml (ถ้าอัพโหลดไฟล์แล้ว)**

```python
# ต้องอัพโหลดไฟล์ .puml ก่อน (ดูด้านล่าง)
display(render_plantuml_from_file('diagrams/stack/stack_push_pop.puml'))
```

---

## ตัวอย่างการใช้งาน

### ตัวอย่างที่ 1: Stack Push/Pop Flowchart

```python
# เพิ่ม cell นี้ใน Stack Tutorial
uml = """
@startuml
skinparam backgroundColor #FEFEFE
skinparam activity {
  BackgroundColor LightBlue
  BorderColor DarkSlateGray
}

start
:Operation: push() or pop()?;

if (Operation?) then (PUSH)
  :Add item to top;
  :Increment size;
  :Return success;
else (POP)
  if (Stack empty?) then (yes)
    :Throw exception;
    stop
  else (no)
    :Remove top item;
    :Decrement size;
    :Return item;
  endif
endif
stop
@enduml
"""

display(render_plantuml(uml))
```

### ตัวอย่างที่ 2: LinkedList Cycle Detection

```python
# Floyd's Cycle Detection Algorithm
uml = """
@startuml
start
:Initialize slow = head;
:Initialize fast = head;

while (fast != null AND fast.next != null?) is (true)
  :slow = slow.next;
  :fast = fast.next.next;

  if (slow == fast?) then (yes)
    :Cycle detected!;
    stop
  endif
endwhile (false)

:No cycle;
stop
@enduml
"""

display(render_plantuml(uml))
```

---

## อัพโหลดไฟล์ .puml ไปยัง Colab

### วิธีที่ 1: อัพโหลดผ่าน Colab UI (ง่ายที่สุด)

1. **อัพโหลดไฟล์:**
   ```python
   # รันใน Colab cell
   from google.colab import files
   uploaded = files.upload()
   # เลือกไฟล์ .puml จากเครื่อง
   ```

2. **ใช้งาน:**
   ```python
   # สมมติอัพโหลด stack_push_pop.puml
   display(render_plantuml_from_file('stack_push_pop.puml'))
   ```

### วิธีที่ 2: อัพโหลดพร้อม Notebooks ไปยัง GitHub

1. **โครงสร้างใน GitHub:**
   ```
   your-repo/
   ├── linear data structure/
   │   ├── LinkedList_Tutorial.ipynb
   │   ├── Stack_Tutorial.ipynb
   │   └── diagrams/
   │       ├── stack/
   │       │   ├── stack_push_pop.puml
   │       │   └── dfs_traversal.puml
   │       └── linkedlist/
   │           └── ll_cycle_detection.puml
   ```

2. **ใน Colab (เมื่อเปิดจาก GitHub):**
   ```python
   # ถ้าเปิด notebook จาก GitHub
   # ต้องโหลด .puml files ด้วย

   import requests

   base_url = "https://raw.githubusercontent.com/YOUR_USERNAME/YOUR_REPO/main/linear%20data%20structure/diagrams"

   def load_puml_from_github(diagram_path):
       """Load .puml from GitHub raw URL"""
       url = f"{base_url}/{diagram_path}"
       response = requests.get(url)
       if response.status_code == 200:
           return response.text
       else:
           print(f"Error loading {diagram_path}")
           return None

   # ใช้งาน
   uml = load_puml_from_github("stack/stack_push_pop.puml")
   if uml:
       display(render_plantuml(uml))
   ```

### วิธีที่ 3: Mount Google Drive (ถ้าไฟล์อยู่ใน Drive)

1. **Mount Drive:**
   ```python
   from google.colab import drive
   drive.mount('/content/drive')
   ```

2. **ใช้งาน:**
   ```python
   # สมมติโฟลเดอร์อยู่ที่ My Drive/DataStructure_Tutorials
   diagram_path = '/content/drive/MyDrive/DataStructure_Tutorials/diagrams/stack/stack_push_pop.puml'
   display(render_plantuml_from_file(diagram_path))
   ```

---

## 🎨 PlantUML Syntax Reference

### Basic Activity Diagram

```plantuml
@startuml
start
:Step 1;
:Step 2;
if (Condition?) then (yes)
  :Action A;
else (no)
  :Action B;
endif
stop
@enduml
```

### While Loop

```plantuml
@startuml
start
while (Condition?) is (true)
  :Process;
endwhile (false)
stop
@enduml
```

### Colors & Styles

```plantuml
@startuml
skinparam backgroundColor #FEFEFE
skinparam activity {
  BackgroundColor<< Success >> LightGreen
  BackgroundColor<< Failure >> LightCoral
  BackgroundColor<< Process >> LightBlue
}

start
:Normal step;
:Success step;
<<Success>>
:Failure step;
<<Failure>>
stop
@enduml
```

---

## 📊 PlantUML ใน Tutorials ปัจจุบัน

### LinkedList Tutorial (มี PlantUML แล้ว)
- ✅ `ll_reverse.puml` - Reverse linked list
- ✅ `ll_cycle_detection.puml` - Floyd's algorithm
- ✅ `ll_merge_sorted.puml` - Merge two sorted lists
- ✅ `ll_lru_cache.puml` - LRU Cache operations

### Stack Tutorial (มี PlantUML แล้ว)
- ✅ `stack_push_pop.puml` - Push/Pop operations
- ✅ `infix_to_postfix.puml` - Expression conversion
- ✅ `postfix_evaluation.puml` - Postfix evaluation
- ✅ `dfs_traversal.puml` - DFS algorithm
- ✅ `backtracking_nqueens.puml` - N-Queens backtracking

### Queue Tutorial (ยังไม่มี)
แนะนำให้สร้าง:
- `queue_enqueue_dequeue.puml` - Basic operations
- `bfs_traversal.puml` - BFS algorithm
- `circular_queue.puml` - Circular queue

### PriorityQueue Tutorial (ยังไม่มี)
แนะนำให้สร้าง:
- `heap_insert.puml` - Bubble-up operation
- `heap_extract_min.puml` - Bubble-down operation
- `dijkstra.puml` - Dijkstra algorithm

---

## 🔧 Troubleshooting

### ปัญหาที่ 1: ไม่แสดง Diagram

**สาเหตุ:**
- ไม่มี internet connection
- PlantUML server ล่ม (หายาก)

**วิธีแก้:**
```python
# ตรวจสอบ URL ที่สร้าง
uml = "@startuml\nAlice -> Bob\n@enduml"
compressed = zlib.compress(uml.encode('utf-8'))[2:-4]
plantuml_alphabet = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz-_'
encoded = ''.join(plantuml_alphabet[(b >> 4) & 0x3F] + plantuml_alphabet[b & 0x3F] for b in compressed)
url = f"http://www.plantuml.com/plantuml/png/{encoded}"
print(f"URL: {url}")  # คัดลอก URL นี้ไปเปิดใน browser ทดสอบ
```

### ปัญหาที่ 2: File Not Found (.puml)

**วิธีแก้:**
```python
# ตรวจสอบว่าไฟล์อยู่ที่ไหน
import os
print("Current directory:", os.getcwd())
print("Files:", os.listdir('.'))

# ถ้าใช้ Drive
from google.colab import drive
drive.mount('/content/drive')
print("Drive files:", os.listdir('/content/drive/MyDrive'))
```

### ปัญหาที่ 3: UnicodeDecodeError

**วิธีแก้:**
```python
# เปิดไฟล์ด้วย encoding='utf-8' อย่างชัดเจน
def render_plantuml_from_file(file_path):
    with open(file_path, 'r', encoding='utf-8') as f:
        uml_code = f.read()
    return render_plantuml(uml_code)
```

---

## 💡 Best Practices

### 1. เพิ่มฟังก์ชันตอนต้น Notebook
```python
# Cell แรกๆ ของ notebook
# เพื่อให้ทุก cell ใช้ได้
from IPython.display import Image, display
import zlib

def render_plantuml(uml_code):
    # ... code ...
    pass
```

### 2. ใช้ Markdown สำหรับคำอธิบาย
```markdown
## Algorithm Flowchart

ต่อไปนี้คือ flowchart แสดงขั้นตอนของ Push/Pop operations:
```

### 3. Comment ใน PlantUML
```plantuml
@startuml
' This is a comment
start
:Step 1; ' Inline comment
note right
  This is a note
  explaining the step
end note
@enduml
```

### 4. สร้างหลาย Versions
```python
# Version 1: Simple
simple_uml = """@startuml
start
:Process;
stop
@enduml"""

# Version 2: Detailed
detailed_uml = """@startuml
start
if (Check?) then (yes)
  :Action A;
else (no)
  :Action B;
endif
stop
@enduml"""

display(render_plantuml(simple_uml))
display(render_plantuml(detailed_uml))
```

---

## 📚 เพิ่มเติม

### Alternative: Local PlantUML (ถ้าไม่มี Internet)

```python
# ติดตั้ง PlantUML locally (ต้องมี Java)
!apt-get install -y default-jre graphviz
!wget http://sourceforge.net/projects/plantuml/files/plantuml.jar/download -O plantuml.jar

# ใช้งาน
def render_plantuml_local(uml_code):
    with open('temp.puml', 'w') as f:
        f.write(uml_code)
    !java -jar plantuml.jar temp.puml
    return Image('temp.png')
```

### PlantUML Resources

- **Official Docs:** [https://plantuml.com](https://plantuml.com)
- **Activity Diagram:** [https://plantuml.com/activity-diagram-beta](https://plantuml.com/activity-diagram-beta)
- **Examples:** [https://real-world-plantuml.com](https://real-world-plantuml.com)

---

## ✅ สรุป

**3 ขั้นตอนง่ายๆ:**

1. **เพิ่มฟังก์ชัน `render_plantuml()` ใน notebook**
2. **อัพโหลดไฟล์ .puml (ถ้ามี) หรือเขียน inline**
3. **รัน `display(render_plantuml(uml))` เพื่อแสดง**

**เสร็จแล้ว!** 🎉

---

**Happy Diagramming! 📐**
