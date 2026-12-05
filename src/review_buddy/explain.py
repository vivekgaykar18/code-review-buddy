"""Plain-language notes for each review category.

These notes describe the category. They do not point at a line of code.
"""

from __future__ import annotations

EXPLANATIONS: dict[str, dict[str, object]] = {
    "syntax": {
        "heading": "Python cannot run this yet",
        "meaning": (
            "A keyword, mark, or indent is in the wrong shape, so Python "
            "stops before the program can start."
        ),
        "next": [
            "Read the message Python prints, including the line number.",
            "Check colons on def, if, for, and while.",
            "Check quotes, brackets, and indentation. Use spaces, not tabs.",
        ],
    },
    "naming": {
        "heading": "The names are hard to follow",
        "meaning": (
            "The steps may work, but the names are cryptic or use a style "
            "Python programmers do not expect. A reader has to guess what each name holds."
        ),
        "next": [
            "Rename one function so the name says what it returns.",
            "Use snake_case for functions and variables, like total_price.",
            "Keep a short name such as i only for a loop counter.",
        ],
    },
    "logic": {
        "heading": "A step probably does the wrong thing",
        "meaning": (
            "The file is valid Python, but a boundary, a starting value, "
            "or a comparison does not match the usual goal of the snippet."
        ),
        "next": [
            "Pick one small input and write the output you expect on paper.",
            "Check the start and stop of every range, and the first value of every counter.",
            "Call the function twice if it saves a default list, and see whether the calls share state.",
        ],
    },
    "efficiency": {
        "heading": "This works harder than it needs to",
        "meaning": (
            "The result can be right, but the code repeats a big step inside a loop. "
            "It will feel slow once the input grows."
        ),
        "next": [
            "Look for a sort, a scan, or a string rebuild that sits inside a loop.",
            "Build a string with ''.join(...) instead of adding strings one by one.",
            "Ask whether a set or a dict can replace a nested loop over a list.",
        ],
    },
    "readability": {
        "heading": "This is hard to read in one pass",
        "meaning": (
            "The code may do the right thing, but deep nesting, a very long line, "
            "or a pile of unexplained numbers hides the goal."
        ),
        "next": [
            "Give a name to one magic number, close to the line that uses it.",
            "Split the deepest branch into a helper with a clear name.",
            "Keep each line short enough to read without sideways scrolling.",
        ],
    },
    "clean": {
        "heading": "No common beginner issue stood out",
        "meaning": (
            "The names and the shape look like code a new Python programmer can reread. "
            "That is not a proof that the answer matches the assignment."
        ),
        "next": [
            "Run one example you can check by hand.",
            "Compare the function name with what it actually returns.",
            "If tests exist, run those before you call the code finished.",
        ],
    },
}


def explanation_for(label: str) -> dict[str, object]:
    if label not in EXPLANATIONS:
        raise KeyError(f"Unknown label: {label}")
    return EXPLANATIONS[label]
