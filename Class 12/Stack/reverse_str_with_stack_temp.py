def reverse_string_with_stack(text):
    char_stack = list(text)
    reversed_chars = []

    while char_stack:
        reversed_chars.append(char_stack.pop())

    return "".join(reversed_chars)


def main():
    original = input("Enter the string to be reversed : ")
    reversed_text = reverse_string_with_stack(original)

    print("Original : ", original)
    print("Reversed : ", reversed_text)


main()