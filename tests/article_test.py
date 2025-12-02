import pytest
from lib.author import Author
from lib.article import Article
from lib.magazine import Magazine


def test_article_creation():
    a1 = Author('Bob')
    m1 = Magazine('Science Weekly', 'Science')
    art1 = Article(a1, m1, 'Quantum Mechanics Simplified')

    assert art1.author == a1
    assert art1.magazine == m1
    assert art1.title == 'Quantum Mechanics Simplified'

    with pytest.raises(Exception):
        art2 = Article('NotAnAuthor', m1, 'Title')

    with pytest.raises(Exception):
        art3 = Article(a1, 'NotAMagazine', 'Title')

    with pytest.raises(Exception):
        Article(a1, m1, 'AI')  

    with pytest.raises(Exception):
        Article(a1, m1, 'A'*51)  
