# 📂 Smart File Organizer (Python CLI Automation Tool)

A powerful and automated file organization tool built with Python.
This project intelligently sorts files into categorized folders (Images, Documents, Videos, Audio, Archives, Others) based on file extensions.

Designed with real-world usability in mind, it includes **CLI support, dry-run mode, and logging**, making it a practical automation utility.

---

## 🚀 Features

* 📁 Automatically organizes files by type
* 🧠 Smart categorization using file extensions
* ⚡ Command-line interface (CLI using argparse)
* 🔍 Dry-run mode (preview changes without modifying files)
* 📝 Logging system (tracks all actions in a log file)
* 📦 Creates folders automatically if they don’t exist
* 🛡️ Safe handling of unknown file types (moved to "Others")

---

## 🧠 Project Purpose

Managing cluttered folders manually is inefficient.
This tool automates file organization and demonstrates key programming concepts:

* File system operations
* Automation scripting
* CLI tool development
* Real-world problem solving

---

## 🛠️ Tech Stack

* Python 3
* `os` module (file handling)
* `shutil` module (file movement)
* `argparse` (CLI arguments)
* `datetime` (logging timestamps)

---

## 📦 Installation

1. Clone the repository:

git clone https://github.com/Zahid193/smart-file-organizer.git
cd smart-file-organizer

2. Run the script:

python organizer.py /path/to/folder

---

## ⚙️ Usage

### 🔹 Organize Files

python organizer.py /path/to/folder

---

### 🔹 Dry Run Mode (Preview Only)

python organizer.py /path/to/folder --dry-run

👉 Shows what will happen without actually moving files.

---

## 📸 Example Output

Moved: photo.png → Images
Moved: report.pdf → Documents
Moved: video.mp4 → Videos
Moved: song.mp3 → Audio

---

### Dry Run Example

[DRY RUN] photo.png → Images
[DRY RUN] report.pdf → Documents

---

## 📝 Logging

All actions are saved in:

organizer.log

Example log entry:

2026-05-07 12:45:10 - Moved: photo.png → Images

---

## 📁 Supported File Categories

| Folder    | Extensions             |
| --------- | ---------------------- |
| Images    | jpg, jpeg, png, gif    |
| Documents | pdf, docx, txt, pptx   |
| Videos    | mp4, mkv, avi          |
| Audio     | mp3, wav               |
| Archives  | zip, rar               |
| Others    | All unknown file types |

---

## 📁 Project Structure

smart-file-organizer/
│
├── organizer.py
├── README.md
├── organizer.log
└── .gitignore

---

## 🔮 Future Improvements

* GUI version (Tkinter)
* Drag-and-drop support
* Automatic Downloads folder monitoring
* Duplicate file detection
* File size filtering
* Scheduled automation

---

## ⚠️ Disclaimer

This project is created for **educational and automation purposes only**.
Always verify important files before organizing sensitive directories.

The author is not responsible for any data loss due to incorrect usage.

---

## 👨‍💻 Author

**Zahid Qureshi**

GitHub: https://github.com/Zahid193

---

## ⭐ Support

If you found this project useful:

* ⭐ Star the repository
* 🍴 Fork it
* 📢 Share it

---

## 📌 Project Status

✅ Active
🚀 Continuously improving

## 📸 Demo

![Demo](screenshot.png)
