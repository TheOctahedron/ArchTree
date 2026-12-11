from pathlib import Path

def generate_tree(directory, config, prefix=""):

    match config["show_excluded_items"]:
        case True:
            entries = sorted(directory.iterdir())
        case False:
            entries = sorted(
                entry for entry in directory.iterdir()
                if entry.name not in config["excluded_entries"]
            )

    for index, entry in enumerate(entries):

        is_last = index == len(entries)-1 # check if it is the last entry
        is_directory = entry.is_dir()

        if is_last:
            branch = "└── "
        else:
            branch = "├── "

        tree_part = f"{prefix}{branch}{entry.name}"

        if is_directory:
            tree_part += "/" # Add a slash meaning directory

        if config["show_arrows"]:
            print(f"{tree_part:<{config['arrow_indent']}}←") # Add arrows
        else:  
            print(tree_part)

        
        if is_last:
            next_prefix = prefix + "    "
        else:
            next_prefix = prefix + "│   "

        if is_directory:
            generate_tree(entry, config, next_prefix)