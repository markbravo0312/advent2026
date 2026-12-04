import pathlib

FILENAME = "input.txt"

def input_path(curr) : 
    return pathlib.Path(curr).parent.resolve() / FILENAME







def read_to_array(filename) :
    pass