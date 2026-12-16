from pathlib import Path
from octatree.data.config_manager import load_config, save_config




def configuration_input(input_description):
    while True:
        user_input = input(input_description + " \n[Y/N] ").strip().upper()
        match user_input:
            case "Y":
                print("Enabled.")
                return True
            case "N":
                print("Disabled.")
                return False
            case _:
                print("ERROR: Follow the requirements for entering consent.") # Handling invalid input.
                continue




def configure_tree(directory: Path) -> tuple[Path, dict, str]: 

    config = load_config()

    config["show_excluded_items"] = configuration_input("\n\nShow excluded items from the directory tree (.git, __pycache__, ...)?")
    print("You can always change the excludes. PATH TO CONFIGS: '~/data/config.json'")


    config["show_arrows"] = configuration_input("\n\nEnable arrows (←) to each item in the architectural tree?")
    if config["show_arrows"]:
        while True:
            try: 
                config["arrow_indent"] = int(input("\nEnter arrow indent (recommended: 50) "))
                if config["arrow_indent"] < 0:
                    print("ERROR: Arrow indent cannot be a negative number")
                    continue
                break
            except ValueError as error:
                print(f"ERROR: {error}")
                continue
    else:
        # Set arrow_indent to 0 to avoid an uninitialized variable
        config["arrow_indent"] = 0 

    save_config(config)

    # Last parameter: 'prefix' (graphical continuation of the tree).
    return directory, config, ""