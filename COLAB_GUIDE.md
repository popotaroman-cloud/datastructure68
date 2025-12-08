# 🚀 คู่มือการใช้งาน Jupyter Notebooks กับ Google Colab

## สารบัญ
1. [วิธีที่ 1: อัพโหลดผ่าน Google Drive (แนะนำสำหรับผู้เริ่มต้น)](#วิธีที่-1-google-drive)
2. [วิธีที่ 2: อัพโหลดผ่าน GitHub (แนะนำสำหรับแชร์)](#วิธีที่-2-github)
3. [วิธีที่ 3: Upload โดยตรงใน Colab (รวดเร็ว)](#วิธีที่-3-upload-ตรง)
4. [การแก้ปัญหาที่พบบ่อย](#troubleshooting)

---

## วิธีที่ 1: Google Drive ⭐ (แนะนำ)

### ขั้นตอนที่ 1: อัพโหลดไฟล์ไปยัง Google Drive

1. **เปิด Google Drive**
   - ไปที่ [https://drive.google.com](https://drive.google.com)
   - Login ด้วย Google Account

2. **สร้างโฟลเดอร์ใหม่**
   - คลิกขวาบนพื้นที่ว่าง → **"โฟลเดอร์ใหม่"** (New folder)
   - ตั้งชื่อ: `DataStructure_Tutorials` หรือชื่อที่ต้องการ

3. **อัพโหลด Jupyter Notebooks**
   - เปิดโฟลเดอร์ที่สร้าง
   - คลิก **"ใหม่"** (New) → **"อัพโหลดไฟล์"** (File upload)
   - เลือกไฟล์ทั้ง 4 ไฟล์:
     ```
     ✓ LinkedList_Tutorial.ipynb
     ✓ Stack_Tutorial.ipynb
     ✓ Queue_Tutorial.ipynb
     ✓ PriorityQueue_Tutorial.ipynb
     ```
   - รอให้อัพโหลดเสร็จ (อาจใช้เวลา 1-2 นาที)

### ขั้นตอนที่ 2: เปิดด้วย Google Colab

**วิธีที่ 2.1: เปิดจากไฟล์โดยตรง**
1. คลิกขวาที่ไฟล์ `.ipynb` ใน Google Drive
2. เลือก **"เปิดด้วย"** (Open with)
3. เลือก **"Google Colaboratory"**
4. ✅ เสร็จแล้ว! Notebook จะเปิดใน Colab

**วิธีที่ 2.2: ถ้ายังไม่มี Colab ในรายการ**
1. คลิกขวาที่ไฟล์ → **"เปิดด้วย"** → **"เชื่อมต่อแอปเพิ่มเติม"** (Connect more apps)
2. ค้นหา: **"Colaboratory"**
3. คลิก **"ติดตั้ง"** (Install) หรือ **"เชื่อมต่อ"** (Connect)
4. หลังติดตั้งเสร็จ → คลิกขวาไฟล์อีกครั้ง → "เปิดด้วย" → "Google Colaboratory"

### ขั้นตอนที่ 3: เริ่มใช้งาน

1. **รัน Code Cell:**
   - คลิกปุ่ม ▶️ ข้างซ้ายของแต่ละ cell
   - หรือกด `Shift + Enter` เพื่อรันและไปยัง cell ถัดไป

2. **ติดตั้ง Libraries (ถ้าจำเป็น):**
   ```python
   # Colab มี libraries พื้นฐานติดตั้งอยู่แล้ว!
   # ไม่ต้องติดตั้งเพิ่ม สำหรับ tutorials เหล่านี้
   import numpy as np
   import matplotlib.pyplot as plt
   import pandas as pd
   import heapq
   from collections import deque
   ```

3. **บันทึกการเปลี่ยนแปลง:**
   - Colab จะ autosave ไปยัง Google Drive อัตโนมัติ
   - หรือกด `Ctrl+S` (Windows) / `Cmd+S` (Mac)

---

## วิธีที่ 2: GitHub 🌐 (แนะนำสำหรับแชร์)

### ขั้นตอนที่ 1: สร้าง GitHub Repository

1. **สร้าง Repository:**
   - ไปที่ [https://github.com/new](https://github.com/new)
   - ตั้งชื่อ: `data-structure-tutorials-th`
   - เลือก **Public** (ถ้าต้องการให้คนอื่นเข้าถึงได้)
   - คลิก **"Create repository"**

2. **อัพโหลดไฟล์ผ่าน Git:**

   **แบบที่ 1: ใช้ Command Line**
   ```bash
   # เปิด Command Prompt หรือ Terminal
   cd "e:\datastructure"

   # Initialize Git (ถ้ายังไม่ได้ทำ)
   git init

   # เพิ่มไฟล์
   git add "linear data structure/*.ipynb"
   git add README.md

   # Commit
   git commit -m "Add data structure tutorials"

   # เชื่อมต่อ GitHub
   git remote add origin https://github.com/YOUR_USERNAME/data-structure-tutorials-th.git

   # Push
   git branch -M main
   git push -u origin main
   ```

   **แบบที่ 2: อัพโหลดผ่าน Web (ง่ายกว่า)**
   - เข้า repository ที่สร้าง
   - คลิก **"Add file"** → **"Upload files"**
   - ลากไฟล์ `.ipynb` ทั้ง 4 ไฟล์มาวาง
   - คลิก **"Commit changes"**

### ขั้นตอนที่ 2: เปิดใน Colab

**URL Format:**
```
https://colab.research.google.com/github/YOUR_USERNAME/YOUR_REPO/blob/main/linear%20data%20structure/LinkedList_Tutorial.ipynb
```

**ตัวอย่าง:**
ถ้า GitHub username = `john` และ repo = `data-structure-tutorials-th`:
```
https://colab.research.google.com/github/john/data-structure-tutorials-th/blob/main/linear%20data%20structure/LinkedList_Tutorial.ipynb
```

### ขั้นตอนที่ 3: เพิ่ม Colab Badges ใน README

แก้ไข `README.md` แทนที่ `YOUR_USERNAME` และ `YOUR_REPO`:

```markdown
## Open in Colab

| Tutorial | Cells | Open in Colab |
|----------|-------|---------------|
| LinkedList | 104 | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/YOUR_USERNAME/YOUR_REPO/blob/main/linear%20data%20structure/LinkedList_Tutorial.ipynb) |
| Stack | 54 | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/YOUR_USERNAME/YOUR_REPO/blob/main/linear%20data%20structure/Stack_Tutorial.ipynb) |
```

ผู้อื่นสามารถคลิก badge เพื่อเปิดใน Colab ทันที!

---

## วิธีที่ 3: Upload ตรง ⚡ (รวดเร็วที่สุด แต่ชั่วคราว)

### ขั้นตอน:

1. **เปิด Google Colab:**
   - ไปที่ [https://colab.research.google.com](https://colab.research.google.com)

2. **Upload Notebook:**
   - คลิก **"File"** → **"Upload notebook"**
   - หรือกด `Ctrl+O`
   - เลือก tab **"Upload"**
   - คลิก **"Choose File"**
   - เลือกไฟล์ `.ipynb` จากเครื่อง

3. **⚠️ ข้อจำกัด:**
   - ไฟล์จะหายเมื่อปิด browser tab
   - ต้องบันทึกไปยัง Drive ถ้าต้องการเก็บถาวร:
     - **"File"** → **"Save a copy in Drive"**

---

## วิธีที่ 4: จาก URL (ถ้ามี Link)

ถ้ามี URL ของ notebook บน GitHub หรือที่อื่น:

1. **เปิด Colab:**
   - ไปที่ [https://colab.research.google.com](https://colab.research.google.com)

2. **เปิดจาก URL:**
   - คลิก **"File"** → **"Open notebook"**
   - เลือก tab **"GitHub"** หรือ **"URL"**
   - Paste URL ของไฟล์ `.ipynb`
   - คลิก search icon

---

## 💡 เปรียบเทียบวิธีต่างๆ

| วิธี | ความง่าย | ถาวร | แชร์ได้ | แนะนำสำหรับ |
|------|----------|------|---------|-------------|
| **Google Drive** | ⭐⭐⭐⭐⭐ | ✅ | ⚠️ | ผู้เริ่มต้น, ใช้ส่วนตัว |
| **GitHub** | ⭐⭐⭐ | ✅ | ✅ | แชร์สาธารณะ, Version control |
| **Upload ตรง** | ⭐⭐⭐⭐⭐ | ❌ | ❌ | ทดสอบเร็วๆ |
| **URL** | ⭐⭐⭐⭐ | ✅ | ✅ | มี link อยู่แล้ว |

---

## 🔧 Troubleshooting

### ปัญหาที่ 1: หา "Google Colaboratory" ไม่เจอใน "เปิดด้วย"

**วิธีแก้:**
1. คลิกขวาไฟล์ → **"เปิดด้วย"** → **"เชื่อมต่อแอปเพิ่มเติม"**
2. ค้นหา: `Colaboratory`
3. คลิก **"ติดตั้ง"**

### ปัญหาที่ 2: Runtime Error เมื่อรัน Code

**วิธีแก้:**
1. **Restart Runtime:**
   - **"Runtime"** → **"Restart runtime"**
2. รันอีกครั้ง

### ปัญหาที่ 3: ไฟล์หาย (Upload ตรง)

**วิธีแก้:**
- บันทึกไปยัง Drive:
  - **"File"** → **"Save a copy in Drive"**

### ปัญหาที่ 4: PlantUML Diagrams ไม่แสดง

**วิธีแก้:**
```python
# รันคำสั่งนี้ใน Colab cell
!pip install plantuml
from IPython.display import Image
# แล้วรัน cell ที่มี PlantUML อีกครั้ง
```

### ปัญหาที่ 5: GitHub URL ไม่ทำงาน

**ตรวจสอบ:**
- ✅ Repository เป็น **Public** (ไม่ใช่ Private)
- ✅ Path ถูกต้อง (ใช้ `%20` แทนช่องว่าง หรือ `%` encoding)
- ✅ ไฟล์อยู่ใน branch `main` (ไม่ใช่ `master`)

**ตัวอย่าง URL ที่ถูกต้อง:**
```
https://colab.research.google.com/github/username/repo/blob/main/folder/file.ipynb
```

---

## 📚 คำแนะนำเพิ่มเติม

### สำหรับผู้เริ่มต้น:
1. ✅ **ใช้ Google Drive** (วิธีที่ 1) - ง่ายและถาวร
2. รัน cell ทีละ cell เพื่อเข้าใจการทำงาน
3. อ่าน comments และคำอธิบายในแต่ละ cell

### สำหรับผู้ที่มีประสบการณ์:
1. ✅ **ใช้ GitHub** (วิธีที่ 2) - แชร์และ version control ได้
2. Fork repository และปรับแต่งเพิ่มเติม
3. สร้าง Pull Request ถ้าต้องการแชร์การปรับปรุง

### สำหรับครู/อาจารย์:
1. อัพโหลดไปยัง GitHub
2. แชร์ Colab links ให้นักเรียน
3. นักเรียนเปิดได้ทันที ไม่ต้องติดตั้งอะไร

---

## 🎓 Keyboard Shortcuts (Colab)

| Shortcut | Action |
|----------|--------|
| `Ctrl/Cmd + Enter` | รัน cell ปัจจุบัน |
| `Shift + Enter` | รัน cell และไปยัง cell ถัดไป |
| `Ctrl/Cmd + M B` | สร้าง cell ใหม่ (ด้านล่าง) |
| `Ctrl/Cmd + M A` | สร้าง cell ใหม่ (ด้านบน) |
| `Ctrl/Cmd + M D` | ลบ cell |
| `Ctrl/Cmd + S` | บันทึก |
| `Ctrl/Cmd + /` | Comment/Uncomment |

---

## 📞 ช่วยเหลือเพิ่มเติม

- **Colab Documentation:** [https://colab.research.google.com/notebooks/intro.ipynb](https://colab.research.google.com/notebooks/intro.ipynb)
- **Colab FAQ:** [https://research.google.com/colaboratory/faq.html](https://research.google.com/colaboratory/faq.html)

---

**สนุกกับการเรียนรู้! 🚀**
