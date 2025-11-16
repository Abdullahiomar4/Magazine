from Author import Author
from Magazine import Magazine
from Article import Article

a1 = Author("Paul Pogba")
a2 = Author("Lionel Messi")

m1 = Magazine("Tech Today", "Technology")
m2 = Magazine("Health Weekly", "Health")

art1 = Article(a1, m1, "The Future of AI")
art2 = Article(a2, m2, "Nutrition Tips for 2025")

print(a1.name)
print(m1.name, m1.category)
print(art1.title)