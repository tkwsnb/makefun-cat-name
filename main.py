from pathlib import Path

CAT_NAME_PART = "Her name is Chairman Meow"
ORIGIN_STORY_PART = (
    "because she sat on my keyboard during a video call, "
    "typed 'mrrp' into the company chat, and has chaired every meeting since."
)
ENTRY_TEXT = ", ".join((CAT_NAME_PART, ORIGIN_STORY_PART))


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_bytes(ENTRY_TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
