def reverse_string(s: str) -> str:
    """
    Returns the reverse of the input string.

    Example:
      reverse_string("hello,  ") returns "  ,olleh"
    """
    return s[::-1]

# Test example
if __name__ == "__main__":
    input_str = "hello,  "
    result = reverse_string(input_str)
    print(f"Input:  {repr(input_str)}")
    print(f"Output: {repr(result)}")  # Should print "  ,olleh"