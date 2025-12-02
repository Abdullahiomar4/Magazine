# lib/debug.py

import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from lib.author import Author
from lib.magazine import Magazine
from lib.article import Article

# Create authors
omar = Author('Omar')
haji = Author('Haji')

# Create magazines
tech_mag = Magazine('Tech Today', 'Technology')
food_mag = Magazine('Food Daily', 'Food')
health_mag = Magazine('Health Now', 'Health')

# Create articles
art1 = Article(omar, tech_mag, 'The Future of AI')
art2 = Article(omar, food_mag, '10 Best Recipes')
art3 = Article(haji, tech_mag, 'Quantum Computing Explained')
art4 = Article(haji, health_mag, 'Meditation for Beginners')
art5 = Article(omar, tech_mag, 'AI and Society')

# Print authors
print('Authors:')
for author in [omar, haji]:
    print(f'- {author.name}')

# Print magazines
print('\nMagazines:')
for mag in [tech_mag, food_mag, health_mag]:
    print(f'- {mag.name} ({mag.category})')

# Print articles
print('\nArticles:')
for article in Article.all:
    print(f'- {article.title} by {article.author.name} in {article.magazine.name}')

# Show author articles and magazines
print('\nAuthor Articles and Magazines:')
for author in [omar, haji]:
    print(f'{author.name} articles: {[a.title for a in author.articles()]}')
    print(f'{author.name} magazines: {[m.name for m in author.magazines()]}')
    print(f'{author.name} topic areas: {author.topic_areas()}')

# Show magazine articles and contributors
print('\nMagazine Articles and Contributors:')
for mag in [tech_mag, food_mag, health_mag]:
    print(f'{mag.name} articles: {[a.title for a in mag.articles()]}')
    print(f'{mag.name} contributors: {[a.name for a in mag.contributors()]}')
    print(f'{mag.name} article titles: {mag.article_titles()}')
    print(f'{mag.name} top authors: {[a.name for a in mag.contributing_authors() or []]}')

# Show top publisher
top_pub = Magazine.top_publisher()
print(f'\nTop Publisher: {top_pub.name if top_pub else None}')