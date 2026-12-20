
def card(name, job, city, email, width=28):
    """Return a business card as a multi-line string with a fixed-width frame."""
    border = "+" + "-" * width + "+"
    lines = [border]
    for text in (name, job, city, email):
        lines.append(f"| {text:<{width - 1}}|")
    lines.append(border)
    return "\n".join(lines)


if __name__ == "__main__":
    print(card("Sara Ahmadi", "Junior Developer", "Tehran", "sara@example.com", width=20))
    print()
    print(card("Sara Ahmadi", "Junior Developer", "Tehran", "sara@example.com"))
    print()
    print(card("Ali Rezaei", "Data Analyst", "Shiraz", "ali@example.com", width=30))
    print()
    print(card("Mina Karimi", "Backend Developer", "Isfahan", "mina@example.com", width=36))
