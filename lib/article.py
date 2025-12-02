class Article:
    all = []

    def __init__(self, author, magazine, title):
        self.author = author
        self.magazine = magazine

        if not isinstance(title, str) or not (5 <= len(title) <= 50):
            raise Exception("Title must be a string 5-50 chars")
        if hasattr(self, "_title"):
            raise Exception("Title cannot be changed")
        self._title = title

        Article.all.append(self)

    @property
    def title(self):
        return self._title

    @property
    def author(self):
        return self._author

    @author.setter
    def author(self, value):
        from lib.author import Author  # local import to avoid circular import
        if not isinstance(value, Author):
            raise Exception("Author must be an Author instance")
        self._author = value

    @property
    def magazine(self):
        return self._magazine

    @magazine.setter
    def magazine(self, value):
        from lib.magazine import Magazine  # local import
        if not isinstance(value, Magazine):
            raise Exception("Magazine must be a Magazine instance")
        self._magazine = value
