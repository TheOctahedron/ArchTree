# ArchTree

## PURPOSE
ArchTree - **CLI tool for developers, that generates beautiful directory trees for documentation and other purposes.**

## FEATURES
- Generate directory trees for documentation (Architecture).
- Toggle the visibility of excluded items.
- Toggle the visibility of arrows.
- Control the arrow indent.

## Architecture
```Bash
ArchTree/
├── .gitignore                     ← Git exclusion rules
├── core/                          ← Project logic
│   ├── __init__.py                ← Core package initialization
│   ├── generate_tree.py           ← Recursive tree generator (branch-based)
│   ├── README.md                  ← Documentation for core
│   └── validate_path.py           ← Path validator (error handling)
├── data/                          ← Configuration and data
│   ├── __init__.py                ← Data package initialization
│   ├── config_manager.py          ← Config Manager (handles loading and saving of configs)
│   ├── config.json                ← Project configuration
│   ├── configure_tree.py          ← Handles configuration selection
│   └── README.md                  ← Documentation and data
├── LICENSE                        ← Project license
├── main.py                        ← Application entry point
├── pyproject.toml                 ← Project metadata and dependencies
└── README.md                      ← Project overview and documentation
```