from pathlib import Path 

# Validate the provided project path and return it as a Path object.
def validate_path(project_path: str) -> Path:
    project_path = project_path.strip()

    if project_path == "":
        project_path = "."
    
    result = Path(project_path).resolve()

    if not result.exists():
        raise FileNotFoundError("Project Path does not exist.")
    if not result.is_dir():
        raise NotADirectoryError("Project Path is not a directory.")

    return result