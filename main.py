import json
import os
import time

from printer.ConsolePrinter import ConsolePrinter
from printer.FilePrinter import FilePrinter
from reader import file_reader
from refactorer.refactorer import refactor
from sanitizer.sanitizer import sanitize


def read_file_language():
    print("""
        RefCoBot - Refactorer Code Bot
        This tool refactor a source code you provide it. 
        For that end:
         1. You must put your file in /examples/before folder.
         2. Provide its name.
         3. Provide the programming language.
         4. Wait for the tool to finish. 
         5. The result of refactoring will be stored in /examples/after folder.
    """)
    file_name = input("Please enter the file name: ")
    programming_language = input("Please enter the programming language: ")

    return file_name, programming_language


def get_content_file(file_path: str) -> str | None:
    try:
        file_content = file_reader.read_file(file_path)
        return file_content
    except FileNotFoundError:
        return None


def sanitize_raw_code(raw_source_code: str) -> str:
    sanitized_source_code = sanitize(raw_source_code)
    return sanitized_source_code


def refactor_code(programming_language: str, sanitized_source_code: str) -> str:
    refactored_source_code = refactor(programming_language, sanitized_source_code)
    return refactored_source_code


def manage_results(refactored_results: str, original_file: str) -> str:
    results_json = json.loads(refactored_results)

    console_printer = ConsolePrinter()
    console_printer.print_data('\n****************** REFACTOR RESULTS ******************\n')
    console_printer.print_data('Analysis:\n' + results_json["analysis"] + '\n')
    console_printer.print_data('Improvement Plan:\n' + results_json["improvementPlan"] + '\n')

    file_printer = FilePrinter()
    timestamp = str(int(time.time()))
    new_folder_path = 'examples/after/' + original_file.replace('.', '-') + '-' + timestamp
    os.mkdir(new_folder_path)
    console_printer.print_data('Refactored code will be stored in: ' + new_folder_path + '\n')
    file_printer.print_data(new_folder_path, results_json["refactoredCode"])


if __name__ == "__main__":
    filename, language = read_file_language()
    raw_code = get_content_file(filename)
    if raw_code is not None:
        sanitized_code = sanitize_raw_code(raw_code)
        refactored_code = refactor_code(language, sanitized_code)
        manage_results(refactored_code, filename)
    else:
        console_printer = ConsolePrinter()
        console_printer.print_data('Incorrect file provided. You must provide a valid file. Terminating process.')
