import pytest
from lib.author import Author
from lib.article import Article
from lib.magazine import Magazine

def test_magazine_methods():
    a1 = Author('Charlie')
    a2 = Author('Dana')
    m1 = Magazine('Health Today', 'Health')

    Article(a1, m1, 'Nutrition Basics')
    Article(a1, m1, 'Exercise Tips')
    Article(a1, m1, 'Mental Health Awareness')
    Article(a2, m1, 'Yoga for Beginners')

    arts = m1.articles()
    assert len(arts) == 4

    contribs = m1.contributors()
    assert a1 in contribs and a2 in contribs

    titles = m1.article_titles()
    assert 'Nutrition Basics' in titles

    top_authors = m1.contributing_authors()
    assert a1 in top_authors
    assert a2 not in top_authors

    top_pub = Magazine.top_publisher()
    assert top_pub == m1
