from dataclasses import dataclass, field


class Counter:
    def __init__(self) -> None:
        self.calls = 0

    def hit(self) -> int:
        self.calls += 1
        return self.calls


@dataclass
class Message:
    role: str
    content: str
    tags: list[str] = field(default_factory=list)


counter = Counter()
counter.hit()
print("calls:", counter.hit())

msg = Message(role="user", content="Hi!")
print(msg)
print(msg.role, msg.tags)
