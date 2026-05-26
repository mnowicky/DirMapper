import os
from pathlib import Path
from typing import Union, Optional

def generate_tree(dir_path: Path, prefix: str = '', is_last: bool = True) -> str:
    """Recursively generates a visual tree structure for a directory."""
    tree_str = ""
    branch = '└── ' if is_last else '├── '
    tree_str += f"{prefix}{branch}{dir_path.name}\n"
    
    extension = '    ' if is_last else '│   '
    next_prefix = prefix + extension
    
    if dir_path.is_dir():
        try:
            items = sorted(dir_path.iterdir(), key=lambda x: (x.is_file(), x.name.lower()))
        except PermissionError:
            tree_str += f"{next_prefix}└── [Access Denied]\n"
            return tree_str
            
        count = len(items)
        for i, item in enumerate(items):
            is_last_item = (i == count - 1)
            tree_str += generate_tree(item, next_prefix, is_last_item)
            
    return tree_str

def map_directory(target_dir: Union[str, Path], 
                  output_filename: Optional[str] = None, 
                  output_location: Union[str, Path, None] = None,
                  write_to_file: bool = True) -> Union[Path, str, None]:
    """
    Scans a directory and generates a text-based tree diagram.
    
    Args:
        target_dir: The directory to scan (string or Path object).
        output_filename: The name of the text file. Defaults to '<folder_name>_tree.txt'.
        output_location: Where to save the file. Defaults to the current working directory.
        write_to_file: If True, saves to a .txt file and returns the Path. 
                       If False, returns the tree diagram as a raw string.
        
    Returns:
        A Path object (if saved to file), a string (if write_to_file=False), or None on error.
    """
    target_path = Path(target_dir).resolve()
    
    if not target_path.exists() or not target_path.is_dir():
        print(f"Error: The directory '{target_path}' does not exist or is not a valid directory.")
        return None
    
    # Build the tree in memory
    tree_output = f"{target_path.name}/\n"
    try:
        items = sorted(target_path.iterdir(), key=lambda x: (x.is_file(), x.name.lower()))
        count = len(items)
        for i, item in enumerate(items):
            is_last_item = (i == count - 1)
            tree_output += generate_tree(item, "", is_last_item)
    except PermissionError:
         tree_output += "└── [Access Denied]\n"

    # Return just the string if file writing is disabled
    if not write_to_file:
        return tree_output

    # Otherwise, handle file saving logic
    if not output_filename:
        output_filename = f"{target_path.name}_tree.txt"
        
    if output_location:
        out_dir = Path(output_location).resolve()
        out_dir.mkdir(parents=True, exist_ok=True)
    else:
        out_dir = Path.cwd()
        
    output_file_path = out_dir / output_filename
    
    with open(output_file_path, 'w', encoding='utf-8') as f:
        f.write(tree_output)
        
    return output_file_path

def main():
    """Handles the interactive CLI mode."""
    print("=== Directory Tree Mapper ===")
    target_directory = input("Enter the absolute or relative path to scan: ").strip()
    
    print(f"\nScanning: {Path(target_directory).absolute()}")
    print("Building tree... this may take a moment for massive directories.")
    
    result_path = map_directory(target_directory)
    
    if result_path:
        print(f"\nSuccess! 🌲 Directory tree saved to: {result_path}")

if __name__ == "__main__":
    main()