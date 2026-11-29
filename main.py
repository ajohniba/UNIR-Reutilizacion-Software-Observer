"""Run a deterministic simulation of four news reporters."""
import argparse

from src.channels import MobileAppObserver, TVObserver, WebObserver
from src.publisher import NewsPublisher
from src.reporter import Reporter


def main(interactive: bool = False) -> None:
    """Wire the participants and demonstrate subscription changes."""
    publisher = NewsPublisher()
    web, tv, app = WebObserver(), TVObserver(), MobileAppObserver()
    reporters = [Reporter(f"Reportero {number}", publisher) for number in range(1, 5)]
    for observer in (web, tv, app):
        publisher.subscribe(observer)

    headlines = (
        "La bolsa ha caído",
        "El Real Madrid de nuevo gana la Champions",
        "Se inaugura una nueva biblioteca",
        "Se anuncia una jornada de ciencia",
    )
    # The scripted and interactive modes share the same subscription scenario.
    def headline(index: int) -> str:
        if interactive:
            return input(f"Ingrese titular {index + 1}: ").strip() or headlines[index]
        return headlines[index]

    reporters[0].report(headline(0))
    publisher.unsubscribe(tv)
    publisher.unsubscribe(app)
    print("[Subscription change: TV and App unsubscribed]")
    reporters[2].report(headline(1))
    publisher.subscribe(app)
    print("[Subscription change: App subscribed]")
    reporters[1].report(headline(2))
    publisher.subscribe(tv)
    print("[Subscription change: TV subscribed]")
    reporters[3].report(headline(3))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Run the Observer news simulation.")
    parser.add_argument("--interactive", action="store_true", help="Enter four headlines manually.")
    main(parser.parse_args().interactive)
