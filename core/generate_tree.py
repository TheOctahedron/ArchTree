from pathlib import Path

def generate_tree(directory, config, prefix=""):
    entries = sorted(directory.iterdir())

    for index, entry in enumerate(entries):
        if entry.name in config["excluded_entries"]:
            continue

        is_last = index == len(entries)-1 # check if it is the last entry
        is_directory = entry.is_dir()


        if is_last:
            branch = "└──"
        else:
            branch = "├──"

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