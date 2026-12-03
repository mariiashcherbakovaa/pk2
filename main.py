import nltk
from nltk.corpus import gutenberg, wordnet

nltk.download('gutenberg')
nltk.download('wordnet')

tokens = gutenberg.words('chesterton-ball.txt')
words = sorted(set(w.lower() for w in tokens if w.isalpha()))

found = [w for w in words if wordnet.synsets(w)]
missing = [w for w in words if not wordnet.synsets(w)]

print("Разных слов:", len(words))
print("Есть в WordNet:", len(found), "| нет в WordNet:", len(missing))
print("Примеры слов, которых нет:", missing[:10])