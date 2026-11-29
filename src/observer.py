"""Observer contract."""
from abc import ABC, abstractmethod

from src.news import News


class NewsObserver(ABC):
    """Define the notification operation for every news channel."""

    @abstractmethod
    def update(self, news: News) -> None:
        """Receive a published news event."""
