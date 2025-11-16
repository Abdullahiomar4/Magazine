from Author import Author
from Magazine import Magazine

class Article:
    all_articles = []

    def __init__(self, author, magazine, title: str):
        if not isinstance(author, Author):
            raise Exception("author must be an  Author instance")
        if not isinstance(magazine, Magazine):
            raise Exception("magazine must be a Magazine instance")
        if not isinstance(title, str) or not (5 <= len(title) <= 50):
            raise Exception("Title must be 5-50 characters")

        self._title = title
        self._author = author
        self._magazine = magazine
        Article.all_articles.append(self)

    @property
    def title(self):
        return self._title


