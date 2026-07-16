
import pytest
from articles import Article

@pytest.fixture
def article():
    return Article("Test title")


def test_article_init(article):
   assert article.title == "Test title"
   assert article.content == ""

def test_article_slug(article):
    assert article.slug == "test-title"

def test_article_slug_mocker(mocker, article):
    # given
    mock_slug = mocker.patch("articles.slugify", return_value = "test")

    # when
    got = article.slug

    # then
    assert got == "test"
    mock_slug.assert_called_with("Test title")