# Lazy Downloads Organizer

A simple automation script that organizes your **Downloads** folder (or any folder you choose) by automatically sorting files into category-based subfolders.

This project is built for **AI for Bharat — Week 1: Lazy Automation**.

---

## 🚩 Problem

My Downloads folder becomes messy with:
- PDFs
- Images
- ZIP files
- Documents
- Screenshots
- Random files from college / NPTEL / projects

Manually organizing them every time is boring and time-consuming.

---

## 💡 Solution

A Python script that automatically:

- Detects file types by extension  
- Creates folders like `PDFs`, `Images`, `Zips`, `Docs`, etc.  
- Moves files into the correct folder  
- Cleans your Downloads in **one click**

This helps save time and keeps the workspace clean without manual effort.

---

## ⚙️ How It Works

### Categories handled
| Folder | File Types |
|--------|------------|
| PDFs | `.pdf` |
| Images | `.jpg`, `.jpeg`, `.png` |
| Docs | `.txt`, `.doc`, `.docx`, `.ppt`, `.pptx` |
| Zips | `.zip`, `.rar`, `.7z` |
| Code | `.py`, `.cpp`, `.c`, `.java`, `.js`, `.html`, `.css` |
| Videos | `.mp4`, `.mov`, `.avi`, `.mkv` |

---

## ▶️ How to Run

### Option 1 — Organize Downloads Folder (default)
```bash
python organizer.py
