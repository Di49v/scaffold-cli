# 📂 Scaffold CLI Tool

A lightweight Python utility to **automatically create folder/file structures** from a pasted tree diagram. Perfect for quickly bootstrapping projects without manually creating each directory and file.

---

## 🚀 Features
- Parse text-based tree structures (`tree` output or custom format).
- Create nested folders and empty files at a target location.
- Modular design: parser, builder, CLI entrypoint.
- Cross-platform (Windows, Linux, macOS).

---

## 📦 Installation
Clone or copy the project files:

```bash
git clone https://github.com/Di49v/scaffold-cli.git
cd scaffold-cli
```

Ensure Python 3.8+ is installed.

---

## 🛠 Usage

### 1. Prepare a structure file
Save your desired folder/file layout in a text file (e.g., `tree.txt`):

```
project/
├── src/
│   ├── main.py
│   └── utils.py
├── include/
│   └── utils.hpp
└── README.md
```

### 2. Run the CLI
```bash
python cli.py --structure-file tree.txt --target-path ./MyProject
```

This will generate:

```
MyProject/
├── src/
│   ├── main.py
│   └── utils.py
├── include/
│   └── utils.hpp
└── README.md
```

### 3. Inline Paste (optional extension)
If you prefer pasting directly instead of saving to a file, you can pipe input:

```bash
cat <<EOF | python cli.py --structure-file /dev/stdin --target-path ./Demo
demo/
├── app/
│   └── main.py
└── requirements.txt
EOF
```

---

## ⚙️ Command Options
- `--structure-file` → Path to text file containing the tree (required).
- `--target-path` → Destination folder where structure will be created (required).

---

## 🧩 Project Modules
- **parser.py** → Converts text tree into nested dictionary.
- **builder.py** → Creates folders/files from parsed tree.
- **cli.py** → Command-line interface with argument parsing.

---

## 📖 Example Workflow
1. Write your desired structure in `tree.txt`.
2. Run the CLI with target path.
3. Instantly get a reproducible folder/file scaffold.

---

## 🔒 Notes
- Files are created empty by default.
- Existing folders are reused (`os.makedirs(..., exist_ok=True)`).
- Safe to run multiple times; only missing files/folders are added.