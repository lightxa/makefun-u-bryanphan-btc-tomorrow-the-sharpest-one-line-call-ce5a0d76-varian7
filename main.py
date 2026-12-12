"""One line BTC call: exact close, one mechanism, no hedge."""

from pathlib import Path


CLOSE = "$95,170"
TRIGGER = "$94,000"
MECHANISM = "forces dealers short those calls to buy spot"
FINISH = "Sunday gamma hedging squeezes shorts into the close"


def build_call() -> str:
    return (
        f"BTC closes tomorrow at {CLOSE}: holding above {TRIGGER} "
        f"{MECHANISM}, and {FINISH}."
    )


def main() -> None:
    call = build_call()
    if not 1 <= len(call) <= 160:
        raise ValueError(f"call length {len(call)} outside 1..160")
    if call.count(".") != 1 or not call.endswith("."):
        raise ValueError("call must be exactly one sentence")
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(call, encoding="utf-8")


if __name__ == "__main__":
    main()
