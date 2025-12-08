"""
Template Cell สำหรับ PlantUML ใน Jupyter Notebook
Copy code ใน cell นี้ไปใส่ใน notebook ของคุณ
"""

print("""
=== CELL 1: PlantUML Renderer Function ===
Copy code ด้านล่างนี้ไปใส่ใน Code Cell ตอนต้น notebook:

------- START COPY FROM HERE -------
""")

cell1_code = '''# PlantUML Renderer Function
from IPython.display import Image, display
import zlib

def render_plantuml(uml_code):
    """
    Render PlantUML diagram using online server

    Args:
        uml_code (str): PlantUML code (with @startuml and @enduml)

    Returns:
        IPython.display.Image: Rendered diagram

    Example:
        uml = """
        @startuml
        Alice -> Bob: Hello
        @enduml
        """
        display(render_plantuml(uml))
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

    Example:
        display(render_plantuml_from_file('diagrams/stack/stack_push_pop.puml'))
    """
    with open(file_path, 'r', encoding='utf-8') as f:
        uml_code = f.read()
    return render_plantuml(uml_code)

print('✓ PlantUML renderer loaded!')
print('\\nUsage:')
print('  1. From string: display(render_plantuml(uml_string))')
print('  2. From file:   display(render_plantuml_from_file("path/to/file.puml"))')
print('\\nNote: Internet connection required')
'''

print(cell1_code)
print("------- END COPY -------\n")

print("""
=== CELL 2: ตัวอย่างการใช้งาน (Inline) ===
Copy code ด้านล่างนี้เพื่อทดสอบ:

------- START COPY FROM HERE -------
""")

cell2_code = '''# ตัวอย่าง: Stack Push Operation Flowchart
uml = """
@startuml
skinparam backgroundColor #FEFEFE
skinparam activity {
  BackgroundColor LightBlue
  BorderColor DarkSlateGray
}

title Stack Push Operation

start
:Receive item to push;

if (Stack full?) then (yes)
  :Resize array;
  note right: O(n) operation
else (no)
  :Continue;
endif

:Place item at top;
:Increment size;
:Return success;

stop

legend right
  Time Complexity: O(1) amortized
  Space Complexity: O(1)
endlegend
@enduml
"""

display(render_plantuml(uml))
'''

print(cell2_code)
print("------- END COPY -------\n")

print("""
=== CELL 3: ตัวอย่างจากไฟล์ .puml (ถ้ามีไฟล์) ===

------- START COPY FROM HERE -------
""")

cell3_code = '''# วิธีที่ 1: ถ้าอัพโหลดไฟล์แล้ว
from google.colab import files

# อัพโหลดไฟล์ .puml
uploaded = files.upload()

# แสดง diagram (สมมติอัพโหลด stack_push_pop.puml)
display(render_plantuml_from_file('stack_push_pop.puml'))
'''

print(cell3_code)
print("------- END COPY -------\n")

print("""
=== CELL 4: จาก GitHub (ถ้า notebooks อยู่บน GitHub) ===

------- START COPY FROM HERE -------
""")

cell4_code = '''# โหลด .puml จาก GitHub
import requests

def load_puml_from_github(username, repo, path):
    """
    โหลดไฟล์ .puml จาก GitHub

    Args:
        username: GitHub username
        repo: Repository name
        path: Path to .puml file in repo

    Example:
        uml = load_puml_from_github(
            'myname',
            'data-structures',
            'diagrams/stack/stack_push_pop.puml'
        )
        display(render_plantuml(uml))
    """
    base_url = f"https://raw.githubusercontent.com/{username}/{repo}/main"
    url = f"{base_url}/{path}"

    response = requests.get(url)
    if response.status_code == 200:
        return response.text
    else:
        print(f"Error: Cannot load {path}")
        print(f"Status code: {response.status_code}")
        return None

# ใช้งาน (แก้ไข YOUR_USERNAME และ YOUR_REPO)
uml = load_puml_from_github(
    'YOUR_USERNAME',
    'YOUR_REPO',
    'linear%20data%20structure/diagrams/stack/stack_push_pop.puml'
)

if uml:
    display(render_plantuml(uml))
'''

print(cell4_code)
print("------- END COPY -------\n")

print("""
=== CELL 5: จาก Google Drive (ถ้าไฟล์อยู่ใน Drive) ===

------- START COPY FROM HERE -------
""")

cell5_code = '''# Mount Google Drive
from google.colab import drive
drive.mount('/content/drive')

# ใช้งาน (แก้ path ตามโฟลเดอร์ของคุณ)
diagram_path = '/content/drive/MyDrive/DataStructure_Tutorials/diagrams/stack/stack_push_pop.puml'

display(render_plantuml_from_file(diagram_path))
'''

print(cell5_code)
print("------- END COPY -------\n")

print("="*60)
print("✓ All templates ready!")
print("="*60)
print("\nNext steps:")
print("1. เปิด notebook ใน Colab")
print("2. Copy CELL 1 (PlantUML Renderer) ไปใส่ตอนต้น notebook")
print("3. เลือกวิธีใช้งาน: CELL 2 (inline), CELL 3 (upload), CELL 4 (GitHub), หรือ CELL 5 (Drive)")
print("4. รัน cells และเห็น diagrams!")
