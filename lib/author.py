class Author:
    def __init__(self, name):
        if not isinstance(name, str) or len(name) == 0:
            raise Exception("Name must be a non-empty string")
        if hasattr(self, "_name"):
            raise Exception("Name cannot be changed once set")
        self._name = name

    @property
    def name(self):
        return self._name

    def articles(self):
        from lib.article import Article  # local import to avoid circular import
        return [a for a in Article.all if a.author is self]

    def magazines(self):
        return list({a.magazine for a in self.articles()})

    def add_article(self, magazine, title):
        from lib.article import Article  # local import
        return Article(self, magazine, title)

    def topic_areas(self):
        mags = self.magazines()
        if not mags:
            return None
        return list({m.category for m in mags})
