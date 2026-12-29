"""Online monitors for two temporal patterns."""

class Never:
    def __init__(self, event):
        self.event = event

    def step(self, events):
        return self.event not in events

class Response:
    """Every trigger must be followed by the response within k later steps."""
    def __init__(self, trigger, response, k):
        self.trigger, self.response, self.k = trigger, response, k
        self.age = None

    def step(self, events):
        if self.age is not None:
            self.age += 1
        if self.response in events:
            self.age = None
        elif self.trigger in events and self.age is None:
            self.age = 0
        return self.age is None or self.age < self.k

def check(trace, monitors):
    for i, events in enumerate(trace):
        for name, m in monitors.items():
            if not m.step(events):
                return i, name
    return None

if __name__ == "__main__":
    trace = [{"obstacle"}, set(), set(), set()]
    print(check(trace, {"brake-within-2": Response("obstacle", "brake", 2)}))
