class Author:
    all_authors = []

    def __init__(self, name: str):
        if not isinstance(name, str) or len(name) == 0:
            raise Exception("Author name must be a non-empty string.")
        self._name = name
        Author.all_authors.append(self)

    @property
    def name(self):
        return self._name
