# Grouping Data API (Python Flask)

API sederhana untuk mengelompokkan data JSON berdasarkan `category` dan `sub_category`.  
Hanya dapat diakses menggunakan **POST method**.

---

## 🚀 Cara Menjalankan

### 1. Install Dependencies

```bash
pip install flask
```
### 2. Jalankan Server
```bash
python app.py
```
API berjalan di:
```bash
http://127.0.0.1:5000/parse
```
Body request berupa JSON:

```json
[
  { "id": 1, "name": "Alice", "category": "A", "sub_category": "X" },
  { "id": 2, "name": "Bob", "category": "B", "sub_category": "Y" },
  { "id": 3, "name": "Charlie", "category": "A", "sub_category": "Z" },
  { "id": 4, "name": "David", "category": "B", "sub_category": "X" }
]
```
