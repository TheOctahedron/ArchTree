# Core

## Purpose

'core/' – **the project's business logic**. It is responsible for two main tasks: **validation of entered path** and **the generation of a directory tree**.




## Modules
- generate_tree.py
- validate_path.py




## Responsibilities
'core/generate_tree.py' - **recursive generation of a directory tree with branches, using prefixes to ensure correct output.**

'core/validate_path.py' - **validation of the entered directory path, error handling, and handling of the "." input.**




# Architecture
```Bash
...
├── core/                          ← Core business logic
│   ├── __init__.py                ← Core package initialization
│   ├── generate_tree.py           ← Recursive tree generator (branch-based)
│   ├── README.md                  ← Core documentation
│   └── validate_path.py           ← Path validator (error handling)
...
```