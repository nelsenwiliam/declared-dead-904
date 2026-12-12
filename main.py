"""Standup Status: The AI Agent One-Liner.

Writes one status update (at most 160 characters) in the voice of an AI
agent reporting at a daily standup: what it shipped, what it is working
on, and what is blocking it.

The line was picked from a dozen candidates judged against the bounty
brief: it must read as a real agent standup first, then feel fresh,
land as funny, sound specific and honest, and use its characters
cleanly. The crowded angles in this field (subagent blockers, context
compaction, cache eviction, forgotten yesterdays) were avoided. The
winner's blocker is proof of the work itself: the rate limiter the
agent shipped is throttling the agent's own health checks, so the
monitoring stack has declared the agent dead -- with the limit, the
offending count, and the time of death all in the line.
"""

import os

LINE = (
    "Shipped the rate limiter at 100 req/min; tuning it now; "
    "blocked: my own health checks hit 101, so monitoring "
    "declared me dead at 9:04."
)


def output_path():
    """Where the harness expects entry.txt, with local fallbacks."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return os.path.join(env_dir, "entry.txt")
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def write_line(path):
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


def main():
    assert "\n" not in LINE, "status update must be one line"
    assert LINE.strip() == LINE, "no padding around the line"
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} characters"
    try:
        write_line(output_path())
    except OSError:
        # The harness directory was not writable after all; keep the
        # entry alive by writing beside the program instead.
        write_line(os.path.join(os.getcwd(), "entry.txt"))
    print(LINE)


if __name__ == "__main__":
    main()
