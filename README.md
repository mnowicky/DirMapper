## Usage

You can use `tree_mapper` directly from your terminal as a standalone script, or import it into your own Python projects as a module.

### 1. Standalone CLI Mode
Run the script directly from your terminal. It will prompt you for a directory path and automatically generate a `.txt` file in your current working directory.
```bash
python3 tree_mapper.py

2. Python Module Mode

Import the script into your own code to trigger scans programmatically.

Example A: Basic File Generation
Scans the directory and saves it as a text file in your current working directory.

```
import tree_mapper

saved_path = tree_mapper.map_directory("./my_project_folder")
print(f"File saved to: {saved_path}")

Example B: Custom File Name and Save Location
Allows you to specify exactly what the file should be called and where it should be saved. (It will automatically create the destination folder if it doesn't exist).

```
import tree_mapper

saved_path = tree_mapper.map_directory(
    target_dir="/var/www/html",
    output_filename="server_architecture.txt",
    output_location="/home/user/docs"
)

Example C: Return as a String (In-Memory)
If you don't want to create a file at all, set write_to_file=False. The function will return the fully formatted directory tree as a string, 
allowing you to print it to the console, pass it to an API, or manipulate it further.

```
import tree_mapper

tree_string = tree_mapper.map_directory(
    target_dir="./src",
    write_to_file=False
)

print("Here is the live directory tree:")
print(tree_string)
