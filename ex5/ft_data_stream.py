import random
import typing


def gen_event() -> typing.Generator[tuple[str, str], None, None]:
    players = ["own", "bob", "omar", "dylan"]
    actions = [
        "run",
        "eat",
        "sleep",
        "grab",
        "move",
        "climb",
        "swim",
        "use",
        "release",
    ]

    while True:
        name = random.choice(players)
        action = random.choice(actions)
        yield (name, action)


def consume_event(
    events: list[tuple[str, str]]
) -> typing.Generator[tuple[str, str], None, None]:
    while len(events) > 0:
        index = random.randrange(len(events))
        event = events.pop(index)
        yield event


def main() -> None:
    print("=== Game Data Stream Processor ===")
    event_generator = gen_event()

    for i in range(1000):
        name, action = next(event_generator)
        print(f"Event {i}: Player {name} did action {action}")

    event_list: list[tuple[str, str]] = []

    for i in range(10):
        event_list.append(next(event_generator))

    print(f"Built list of 10 events: {event_list}")

    for event in consume_event(event_list):
        print(f"Got event from list: {event}")
        print(f"Remains in list: {event_list}")


if __name__ == "__main__":
    main()
