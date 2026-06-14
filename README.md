# Notebook-Merger
Python script for merging different notebook files (.ipynb) such as Jupyter files. 

This was created when I needed to merge multiple Jupyter Notebooks together that were made for a Computational Physics university course. 

Easiest way to use this is download the .py script. 

In the terminal, make sure you have Python 3.14 installed (release doesn't matter too much but latest release is better).
Ensure you have pip installed, you can check it by running:

'''pip --version'''

If not, install it (there's plenty of easy ways to do this online, whether you are using linux or windows).

Required libraries: nbformat

In a new terminal, run: '''pip install nbformat'''

Once that's done you can either run this from an IDE (i.e. VSCode, preffered) or run it through a terminal using '''python3 notebook_merger.py''' (Note: if you have a specific directory, make sure you have this in front of the "notebook_merger.py")

Follow the on screen inputs, it will ask you for directories, names, and if you wanted to include anything in merging two files. 

Note: when merging multiple notebooks together, make sure they are collected in a separated folder, otherwise, if you ran this in the "Downloads" folder, it will take a while and possibly add any unneeded notebook files. This works best when the files in a folder are all python files, even better if its all .ipynb files to make this process run faster. 
