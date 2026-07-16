from slugify import slugify
import os
class Article:
    def __init__(self, title):
        self.title = title
        self.content = ""
     
    @property
    def slug(self):
        full_title = self.title.removesuffix('.md').removesuffix('.txt').removesuffix('.html')
        return slugify(full_title)
        
    def load_content(self):
        with open(f"articles/{self.title}", "r", encoding="utf-8") as file:
            self.content = file.read()

    @classmethod
    def all(cls):
        # titles = os.listdir("articles")
        # slug_articles = {}
        # for title in titles:
        #     slug = slugify(title[:-3])
        #     article = Article(title)
        #     article.load_content()
        #     slug_articles[slug] = article
        # return slug_articles

        # PAPKA = "articles"
        # # Agar papka hali mavjud bo'lmasa, bo'sh lug'at qaytaramiz
        # if not os.path.exists(PAPKA):
        #     return {}
            
        titles = os.listdir("articles")
        slug_articles = {}
        
        for title in titles:
            if title.endswith(('.md', '.txt', '.html')):
                article = Article(title)
                article.load_content()
                # Har bir maqolaning o'z slugini kalit qilib saqlaymiz
                slug_articles[article.slug] = article
                
        return slug_articles
