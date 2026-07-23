class FilePrinter:

    def print_data(self, path: str, data) -> None:
        for filename, content in data.items():
            with open(path + '/' + filename, "w", encoding='utf-8') as f:
                f.write(content)
