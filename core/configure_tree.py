from pathlib import Path

def configure_tree(directory: Path) -> tuple[Path, bool, int, str]: 
    while True:
        arrows_input = input("Enable arrows (←) to each item in the architectural tree? \n[Y/N]").strip().upper()

        match arrows_input:
            case "Y":
                while True:
                    try: 
                        arrow_indent = int(input("Enter arrow indent (recommended: 50) "))

                        if arrow_indent < 0:
                            print("Arrow indent cannot be a negative number")
                            continue
                        break
                    except ValueError as error:
                        print(f"ERROR: {error}")
                        continue

                print("Arrows are enabled.")
                show_arrows = True
                break

            case "N":
                print("Arrows are disabled.")
                arrow_indent = 0 # Set arrow_indent to 0 to avoid an uninitialized variable
                show_arrows = False
                break

            case _:
                print("ERROR: Follow the requirements for entering consent.") # Handling invalid input.
                continue
            

    # Last parameter: 'prefix' (graphical continuation of the tree). 
    # It is left empty for the sake of recursion.
    return directory, show_arrows, arrow_indent, "" # Return all configuration