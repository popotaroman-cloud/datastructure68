"""เพิ่ม PlantUML renderer function ให้กับทุก notebook"""
import json
import os

def add_plantuml_function(notebook_path):
    """เพิ่มฟังก์ชัน render_plantuml ให้กับ notebook"""

    with open(notebook_path, 'r', encoding='utf-8') as f:
        nb = json.load(f)

    # ฟังก์ชัน render_plantuml
    plantuml_cell = {
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": [
            "# PlantUML Renderer Function\n",
            "from IPython.display import Image, display\n",
            "import requests\n",
            "import zlib\n",
            "import base64\n",
            "\n",
            "def render_plantuml(uml_code):\n",
            "    \"\"\"\n",
            "    Render PlantUML diagram using online server\n",
            "    \n",
            "    Args:\n",
            "        uml_code (str): PlantUML code (with @startuml and @enduml)\n",
            "    \n",
            "    Returns:\n",
            "        IPython.display.Image: Rendered diagram\n",
            "    \n",
            "    Example:\n",
            "        uml = '''\n",
            "        @startuml\n",
            "        Alice -> Bob: Hello\n",
            "        @enduml\n",
            "        '''\n",
            "        display(render_plantuml(uml))\n",
            "    \"\"\"\n",
            "    # Encode PlantUML code\n",
            "    compressed = zlib.compress(uml_code.encode('utf-8'))[2:-4]\n",
            "    \n",
            "    # Base64-like encoding for PlantUML\n",
            "    plantuml_alphabet = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz-_'\n",
            "    \n",
            "    def encode_byte(b):\n",
            "        return plantuml_alphabet[(b >> 4) & 0x3F] + plantuml_alphabet[b & 0x3F]\n",
            "    \n",
            "    encoded = ''.join(encode_byte(b) for b in compressed)\n",
            "    \n",
            "    # Create URL\n",
            "    url = f\"http://www.plantuml.com/plantuml/png/{encoded}\"\n",
            "    \n",
            "    return Image(url=url)\n",
            "\n",
            "def render_plantuml_from_file(file_path):\n",
            "    \"\"\"\n",
            "    Render PlantUML diagram from .puml file\n",
            "    \n",
            "    Args:\n",
            "        file_path (str): Path to .puml file\n",
            "    \n",
            "    Returns:\n",
            "        IPython.display.Image: Rendered diagram\n",
            "    \n",
            "    Example:\n",
            "        display(render_plantuml_from_file('diagrams/stack/stack_push_pop.puml'))\n",
            "    \"\"\"\n",
            "    with open(file_path, 'r', encoding='utf-8') as f:\n",
            "        uml_code = f.read()\n",
            "    return render_plantuml(uml_code)\n",
            "\n",
            "print('✓ PlantUML renderer loaded!')\n",
            "print('\\nUsage:')\n",
            "print('  1. From string: display(render_plantuml(uml_string))')\n",
            "print('  2. From file:   display(render_plantuml_from_file(\"path/to/file.puml\"))')\n",
            "print('\\nNote: Internet connection required for online PlantUML server')"
        ]
    }

    # หา index ของ cell setup (หลัง imports)
    insert_index = 2  # หลัง title และ imports

    # ตรวจสอบว่ามีฟังก์ชันนี้อยู่แล้วหรือไม่
    has_plantuml = False
    for cell in nb['cells']:
        if 'render_plantuml' in ''.join(cell.get('source', [])):
            has_plantuml = True
            break

    if not has_plantuml:
        nb['cells'].insert(insert_index, plantuml_cell)
        print(f"✓ Added PlantUML renderer to {os.path.basename(notebook_path)}")
        return nb, True
    else:
        print(f"⊘ PlantUML renderer already exists in {os.path.basename(notebook_path)}")
        return nb, False

# Process all tutorials
notebooks = [
    'LinkedList_Tutorial.ipynb',
    'Stack_Tutorial.ipynb',
    'Queue_Tutorial.ipynb',
    'PriorityQueue_Tutorial.ipynb'
]

updated_count = 0

for notebook in notebooks:
    path = notebook
    if os.path.exists(path):
        nb, updated = add_plantuml_function(path)
        if updated:
            with open(path, 'w', encoding='utf-8') as f:
                json.dump(nb, f, ensure_ascii=False, indent=1)
            updated_count += 1

print(f"\n{'='*60}")
print(f"Updated {updated_count} notebooks")
print(f"{'='*60}")

if updated_count > 0:
    print("\n✓ PlantUML renderer added successfully!")
    print("\nในแต่ละ notebook คุณสามารถใช้:")
    print("  1. render_plantuml(uml_string)")
    print("  2. render_plantuml_from_file('path/to/file.puml')")
