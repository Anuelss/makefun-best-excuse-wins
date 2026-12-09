#!/usr/bin/env python3
"""Best Excuse Wins — writes one deadline excuse to entry.txt."""

from pathlib import Path

EXCUSE = (
    "My neighbor's goat ate my router cord, then sat on the "
    "spare cable like security had hired him."
)


def pick_destination() -> Path:
    preferred = Path("/output")
    try:
        preferred.mkdir(parents=True, exist_ok=True)
        probe = preferred / ".write-probe"
        probe.write_text("ok", encoding="utf-8")
        probe.unlink()
        return preferred / "entry.txt"
    except OSError:
        fallback = Path("output")
        fallback.mkdir(parents=True, exist_ok=True)
        return fallback / "entry.txt"


def main() -> None:
    assert 1 <= len(EXCUSE) <= 140, "entry must be 1-140 characters"
    assert EXCUSE.strip(), "entry must not be only whitespace"
    assert "\n" not in EXCUSE, "entry must be one short line"

    target = pick_destination()
    target.write_text(EXCUSE, encoding="utf-8")

    read_back = target.read_text(encoding="utf-8")
    assert read_back == EXCUSE, "read-back verification failed"
    assert 1 <= len(read_back) <= 140
    print(f"wrote {len(EXCUSE)} characters to {target}")


if __name__ == "__main__":
    main()
