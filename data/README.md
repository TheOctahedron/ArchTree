# DATA

## PURPOSE

'data/' – **a directory for project configuration**. It stores **configurations**, **a configuration module**, and **a configuration manager**.




## MODULES
- config.json
- config_manager.py
- configure_tree.py




## RESPONSIBILITIES
'data/config.json' - **the configurations change as selections are made in 'configure_tree.py'.**

'data/config_manager.py' - **handles loading and saving of configs.**

'data/configure_tree.py' - **collects user configuration choices and saves them to 'config.json' (use save_config() from 'data/config_manager.py').**




# Architecture
```Bash
...
├── data/                          ← Configuration and data
│   ├── __init__.py                ← Data package initialization
│   ├── config_manager.py          ← Config Manager (handles loading and saving of configs)
│   ├── config.json                ← Project configuration
│   ├── configure_tree.py          ← Handles configuration selection
│   └── README.md                  ← Documentation for data
...
```