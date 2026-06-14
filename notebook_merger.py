# Author: m4rsval on github https://github.com/m4rsval

# This script merges multiple Jupyter notebooks into a single notebook. It can either merge all notebooks
# in a specified directory or merge two separate notebooks based on user input. The merged notebook will include
# markdown cells indicating the title of each merged notebook and any additional notes or author information provided by
# the user. The final merged notebook is saved to a specified output directory with a user-defined filename.

import nbformat
import os
from nbformat.v4 import new_markdown_cell

init_input = int(input("Enter 1 to merge all notebooks in a directory, or 2 to merge 2 separate notebooks: "))

if init_input == 1:

    # Get user input for directories and output filename
    input_dir = input("Enter the directory containing the .ipynb files: ")

    output_dir = input("Enter the output directory for the .ipynb file: ")
    output_filename = input("Enter the output filename (with .ipynb extension): ")
    output_path = os.path.join(output_dir, output_filename)

    os.makedirs(output_dir, exist_ok=True)


    # Sorts through the input directory and finds all .ipynb files
    all_entries = os.listdir(input_dir)

    notebook_files = [k for k in all_entries if k.endswith(".ipynb")]

    # Main Loop to read and merge notebooks
    nb1 = nbformat.read(os.path.join(input_dir, notebook_files[0]), as_version=4)

    for file in notebook_files[1:]:
        print(f"Processing: {file}")
        nb1.cells.append(new_markdown_cell(f"# Title: {file}"))
        nb2 = nbformat.read(os.path.join(input_dir, file), as_version=4)
        nb1.cells.extend(nb2.cells)


    with open(output_path, "w", encoding="utf-8") as f:
        nbformat.write(nb1, f)

    print(f"Success! Notebook saved to: {os.path.abspath(output_path)}")

elif init_input == 2:

    # Get user input for directories and output filename
    input_dir1 = input("Enter the directory of the 1st .ipynb file: ")
    input_dir2 = input("Enter the directory of the 2nd .ipynb file: ")
    input_name1 = input("Enter the name of the 1st .ipynb file (with .ipynb extension): ")
    input_name2 = input("Enter the name of the 2nd .ipynb file (with .ipynb extension): ")

    file1_path = os.path.join(input_dir1, input_name1)
    file2_path = os.path.join(input_dir2, input_name2)

    output_dir = input("Enter the output directory for the merged .ipynb file: ")
    output_filename = input("Enter the output filename (with .ipynb extension): ")
    output_path = os.path.join(output_dir, output_filename)

    os.makedirs(output_dir, exist_ok=True)

    nb1 = nbformat.read(file1_path, as_version=4)
    nb2 = nbformat.read(file2_path, as_version=4)

    note_input = input("Add a note for the merged notebook: ")
    author_input = input("Add an author for the merged notebook? (y/n): ")

    nb1.cells.append(new_markdown_cell(f"# Title: {input_name1}"))
    nb1.cells.append(new_markdown_cell(f"Note: {note_input}"))

    if author_input.lower() == "y":
        author_name = input("Enter the author's name: ")
        nb1.cells.append(new_markdown_cell(f"## Author: {author_name}"))

    nb1.cells.append(new_markdown_cell(f"Note: {note_input}"))
    nb1.cells.extend(nb2.cells)

    with open(output_path, "w", encoding="utf-8") as f:
        nbformat.write(nb1, f)

    print(f"Success! Merged notebook saved to: {os.path.abspath(output_path)}")