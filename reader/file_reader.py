from os.path import exists

FOLDER_PATH = 'examples/before/'


def read_file(file_path: str) -> str:
    file_path = FOLDER_PATH + file_path

    if not exists(file_path):
        raise FileNotFoundError("File not found")

    with open(file_path, 'r', encoding='utf-8') as f:
        return f.read()
