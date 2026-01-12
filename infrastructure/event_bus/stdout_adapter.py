class StdoutEventBus:
    def publish(self, event) -> None:
        print(f"[EVENT BUS] {event}")

