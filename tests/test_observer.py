"""Verify the Observer contract, routing, and console integration."""
import io
import unittest
from contextlib import redirect_stdout
from dataclasses import FrozenInstanceError
from unittest.mock import patch

from main import main
from src.channels import MobileAppObserver, TVObserver, WebObserver
from src.news import News
from src.observer import NewsObserver
from src.publisher import NewsPublisher
from src.reporter import Reporter


class RecordingObserver(NewsObserver):
    """Record events without using a real distribution channel."""

    def __init__(self) -> None:
        self.events: list[News] = []

    def update(self, news: News) -> None:
        self.events.append(news)


class ObserverTests(unittest.TestCase):
    def setUp(self) -> None:
        self.publisher = NewsPublisher()
        self.news = News("Reporter 1", "Test headline")
        self.first = RecordingObserver()
        self.second = RecordingObserver()

    def test_multiple_observers_receive_same_event(self) -> None:
        self.publisher.subscribe(self.first)
        self.publisher.subscribe(self.second)
        self.publisher.publish(self.news)
        self.assertIs(self.first.events[0], self.news)
        self.assertEqual(self.second.events, [self.news])

    def test_duplicate_subscription_is_ignored(self) -> None:
        self.publisher.subscribe(self.first)
        self.publisher.subscribe(self.first)
        self.publisher.publish(self.news)
        self.assertEqual(self.first.events, [self.news])

    def test_unsubscribe_stops_notifications(self) -> None:
        self.publisher.subscribe(self.first)
        self.publisher.subscribe(self.second)
        self.publisher.unsubscribe(self.first)
        self.publisher.publish(self.news)
        self.assertEqual(self.first.events, [])
        self.assertEqual(self.second.events, [self.news])

    def test_resubscribe_receives_only_future_events(self) -> None:
        self.publisher.subscribe(self.first)
        self.publisher.unsubscribe(self.first)
        self.publisher.publish(self.news)
        self.publisher.subscribe(self.first)
        next_news = News("Reporter 2", "Next headline")
        self.publisher.publish(next_news)
        self.assertEqual(self.first.events, [next_news])

    def test_unsubscribe_unknown_and_publish_without_observers(self) -> None:
        self.publisher.unsubscribe(self.first)
        self.publisher.publish(self.news)
        self.assertEqual(self.first.events, [])

    def test_abstract_contract_and_invalid_subscription(self) -> None:
        with self.assertRaises(TypeError):
            NewsObserver()
        with self.assertRaises(TypeError):
            self.publisher.subscribe(object())

    def test_news_is_immutable(self) -> None:
        with self.assertRaises(FrozenInstanceError):
            self.news.headline = "Modified"

    def test_reporter_preserves_identity_and_headline(self) -> None:
        self.publisher.subscribe(self.first)
        with redirect_stdout(io.StringIO()):
            Reporter("Reporter 4", self.publisher).report("New headline")
        self.assertEqual(self.first.events, [News("Reporter 4", "New headline")])

    def test_concrete_channel_output(self) -> None:
        for channel, label in ((WebObserver(), "Web"), (TVObserver(), "TV"), (MobileAppObserver(), "App")):
            with self.subTest(channel=label):
                output = io.StringIO()
                with redirect_stdout(output):
                    channel.update(self.news)
                self.assertEqual(output.getvalue(), f"{label} – Test headline\n")

    def test_subscription_changes_take_effect_on_next_event(self) -> None:
        publisher = self.publisher
        target = self.second

        class RemovingObserver(NewsObserver):
            def update(self, news: News) -> None:
                publisher.unsubscribe(target)

        publisher.subscribe(RemovingObserver())
        publisher.subscribe(target)
        publisher.publish(self.news)
        publisher.publish(self.news)
        self.assertEqual(target.events, [self.news])

    def test_scripted_simulation_exact_output(self) -> None:
        output = io.StringIO()
        with redirect_stdout(output):
            main()
        expected = [
            "Esperando noticia: Reportero 1 – La bolsa ha caído",
            "Web – La bolsa ha caído", "TV – La bolsa ha caído", "App – La bolsa ha caído",
            "[Subscription change: TV and App unsubscribed]",
            "Esperando noticia: Reportero 3 – El Real Madrid de nuevo gana la Champions",
            "Web – El Real Madrid de nuevo gana la Champions",
            "[Subscription change: App subscribed]",
            "Esperando noticia: Reportero 2 – Se inaugura una nueva biblioteca",
            "Web – Se inaugura una nueva biblioteca", "App – Se inaugura una nueva biblioteca",
            "[Subscription change: TV subscribed]",
            "Esperando noticia: Reportero 4 – Se anuncia una jornada de ciencia",
            "Web – Se anuncia una jornada de ciencia", "App – Se anuncia una jornada de ciencia",
            "TV – Se anuncia una jornada de ciencia",
        ]
        self.assertEqual(output.getvalue().splitlines(), expected)

    def test_interactive_simulation(self) -> None:
        output = io.StringIO()
        with patch("builtins.input", side_effect=["A", "B", "C", "D"]), redirect_stdout(output):
            main(interactive=True)
        lines = output.getvalue().splitlines()
        self.assertEqual([line for line in lines if line.startswith("Web –")],
                         [f"Web – {headline}" for headline in ("A", "B", "C", "D")])
        self.assertNotIn("TV – B", lines)
        self.assertNotIn("App – B", lines)


if __name__ == "__main__":
    unittest.main()
