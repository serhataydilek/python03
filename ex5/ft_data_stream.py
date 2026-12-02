import random
import typing

PLAYERS = ["alice", "bob", "charlie", "dylan"]

ACTIONS = [
    "run", "eat", "sleep", "grab", "move",
    "climb", "swim", "release", "use"
]


def consume_event(
    events: list[tuple[str, str]]
) -> typing.Generator[tuple[str, str], None, None]:
    raise NotImplementedError


def gen_event() -> typing.Generator[tuple[str, str], None, None]:
    while True:
        player = random.choice(PLAYERS)
        action = random.choice(ACTIONS)
        yield (player, action)


def ft_data_stream() -> None:
    print("=== Game Data Stream Processor ===")
    events = gen_event()

    for i in range(1000):
        player, action = next(events)
        print(f"Event {i}: Player {player} did action {action}")

    event_list: list[tuple[str, str]] = []
    for i in range(10):
        event_list.append(next(events))
    print(f"Built list of 10 events: {event_list}")


if __name__ == "__main__":
    ft_data_stream()
