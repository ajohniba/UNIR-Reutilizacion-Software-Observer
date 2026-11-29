"""News producer."""
from src.news import News
from src.publisher import NewsPublisher


class Reporter:
    """Create news events and delegate distribution to a shared publisher."""

    def __init__(self, name: str, publisher: NewsPublisher) -> None:
        self._name = name
        self._publisher = publisher

    def report(self, headline: str) -> None:
        """Create and publish one news event."""
        news = News(self._name, headline)
        print(f"Esperando noticia: {news.reporter_name} – {news.headline}")
        self._publisher.publish(news)
