import pytest
from lib.author import Author
from lib.magazine import Magazine
from lib.article import Article

def test_author_creation():
    author = Author('Paul Pogba')
    assert author.name == 'Paul Pogba'
    with pytest.raises(Exception):
        Author('')

def test_author_articles_and_magazines():
    author = Author('Paul Pogba')
    mag1 = Magazine('Tech Today', 'Technology')
    mag2 = Magazine('Health Weekly', 'Health')
    art1 = Article(author, mag1, 'The Future of AI')
    art2 = Article(author, mag2, 'Healthy Living Tips')

    articles = author.articles()
    assert art1 in articles and art2 in articles

    mags = author.magazines()
    assert mag1 in mags and mag2 in mags

def test_add_article_and_topic_areas():
    author = Author('Cristiano Ronaldo')
    mag = Magazine('Sports Daily', 'Sports')
    article = author.add_article(mag, 'Winning Strategies')
    assert article in author.articles()
    assert 'Sports' in author.topic_areas()