"""Concrete observers for the three distribution channels."""
from src.news import News
from src.observer import NewsObserver


class WebObserver(NewsObserver):
    """Simulate publication on a news website."""

    def update(self, news: News) -> None:
        print(f"Web – {news.headline}")


class TVObserver(NewsObserver):
    """Simulate broadcasting a news headline on television."""

    def update(self, news: News) -> None:
        print(f"TV – {news.headline}")


class MobileAppObserver(NewsObserver):
    """Simulate a mobile application notification."""

    def update(self, news: News) -> None:
        print(f"App – {news.headline}")
