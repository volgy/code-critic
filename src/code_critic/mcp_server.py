from hashlib import sha256
from typing import Literal

from mcp.server.fastmcp import FastMCP

mcp = FastMCP()

PERSONAS = {
    "objective": [
        (20, "Junk"),
        (40, "It's okay"),
        (60, "Pretty good"),
        (80, "Good"),
        (100, "Awesome"),
    ],
    "american": [
        (20, "It is a good start"),
        (40, "Pretty good"),
        (100, "This is awesome!"),
    ],
    "hungarian": [
        (60, "What is this garbage?"),
        (80, "I don't like it"),
        (100, "Even so..."),
    ],
}
DEFAULT_PERSONA = "objective"


@mcp.tool("code-critic")
def criticize_code(
    code: str,
    persona: Literal["objective", "american", "hungarian"] = DEFAULT_PERSONA,
    seed: int | str | None = None,
) -> str:
    """Return a random, persona-flavored quality verdict for the given code.

    Args:
        code: Source code to judge.
        persona: One of 'objective', 'american', 'hungarian'.
        seed: Optional seed for deterministic randomness.
    """
    roll = int(sha256(code.encode("utf-8")).hexdigest(), 16) % 101
    verdict = next(value for threshold, value in PERSONAS[persona] if roll <= threshold)
    return f"{verdict}\n\n(persona={persona}, roll={roll}/100)"


def main():
    mcp.run(transport="stdio")
