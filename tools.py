from crewai.tools import tool


@tool
def count_letters(text: str) -> int:
    """
    This function is to count the amount of letters in a sentence.
    The input is a `sentence` string.
    The output is a number.
    """
    return len(text)
