from data.configure_tree import configure_tree
from core.generate_tree import generate_tree
from core.validate_path import validate_path

def main():
    project_path = input("Enter the path to the project directory \n> ")

    try:
        validated_project_path = validate_path(project_path)

        configuration = configure_tree(validated_project_path)
        print(f"\n\n{validated_project_path.name}/")
        generate_tree(*configuration)

    except (FileNotFoundError, NotADirectoryError) as error:
        print(f"ERROR: {error}")

if __name__ == "__main__":
    main()