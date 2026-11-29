"""Observable subject and subscription management."""
from src.news import News
from src.observer import NewsObserver


class NewsPublisher:
    """Notify registered observers synchronously in registration order."""

    def __init__(self) -> None:
        self._observers: list[NewsObserver] = []

    def subscribe(self, observer: NewsObserver) -> None:
        """Register an observer once by object identity."""
        if not isinstance(observer, NewsObserver):
            raise TypeError("Observer must implement NewsObserver.")
        if not any(item is observer for item in self._observers):
            self._observers.append(observer)

    def unsubscribe(self, observer: NewsObserver) -> None:
        """Remove an observer if registered; otherwise do nothing."""
        self._observers[:] = [item for item in self._observers if item is not observer]

    def publish(self, news: News) -> None:
        """Deliver the event to a snapshot of the subscription list."""
        for observer in tuple(self._observers):
            observer.update(news)
