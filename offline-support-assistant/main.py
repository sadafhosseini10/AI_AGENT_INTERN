import json
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent
FAQ_FILE = BASE_DIR / "faq.json"
TICKETS_FILE = BASE_DIR / "tickets.json"

#work with json file

#if file not found, find what is that 

def load_json(file_path):
    if not file_path.exists():
        if file_path == TICKETS_FILE:
            return []
        raise FileNotFoundError(f"File not found: {file_path.name}")

# open json file and read and translate for python(load)

    with file_path.open("r", encoding="utf-8") as file:
        return json.load(file)

# open and write and save python data to json(dump)

def save_json(file_path, data):
    with file_path.open("w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)


def search_faq(query):
    faq_items = load_json(FAQ_FILE)
    query = query.strip().lower()

    results = []

    if not query:
        return results

    for item in faq_items:
        question = item["question"].lower()
        keywords = item["keywords"]

        if query in question or any(
            query in keyword.lower() for keyword in keywords
        ):
            results.append(item)

    return sorted(results, key=lambda item: item["id"])


def create_ticket(title, description):
    tickets = load_json(TICKETS_FILE)

    new_id = max(
        (ticket["id"] for ticket in tickets),
        default=0
    ) + 1

    ticket = {
        "id": new_id,
        "title": title,
        "description": description,
        "status": "Open"
    }

    tickets.append(ticket)
    save_json(TICKETS_FILE, tickets)

    return ticket


def get_ticket(ticket_id):
    tickets = load_json(TICKETS_FILE)

    for ticket in tickets:
        if ticket["id"] == ticket_id:
            return ticket

    return None


def show_commands():
    print("\nAvailable commands:")
    print("help <search text>")
    print("report")
    print("status <ticket id>")
    print("commands")
    print("exit")


def handle_help(argument):
    if not argument:
        print("Usage: help <search text>")
        return

    results = search_faq(argument)

    if not results:
        print("پاسخ مرتبط پیدا نشد؛ برای ثبت مشکل از report استفاده کنید")
        return

    for item in results:
        print(f"\nQ: {item['question']}")
        print(f"A: {item['answer']}")


def handle_report():
    title = input("Ticket title: ").strip()

    while not title:
        print("Title cannot be empty.")
        title = input("Ticket title: ").strip()

    description = input("Ticket description: ").strip()

    while not description:
        print("Description cannot be empty.")
        description = input("Ticket description: ").strip()

    ticket = create_ticket(title, description)
    print(f"Ticket created successfully. ID: {ticket['id']}")


def handle_status(argument):
    if not argument:
        print("Usage: status <ticket id>")
        return

    try:
        ticket_id = int(argument)
    except ValueError:
        print("Ticket ID must be a number.")
        return

    ticket = get_ticket(ticket_id)

    if ticket is None:
        print("Ticket not found.")
        return

    print(f"\nID: {ticket['id']}")
    print(f"Title: {ticket['title']}")
    print(f"Description: {ticket['description']}")
    print(f"Status: {ticket['status']}")



def main():
    # Check JSON files before starting the application
    try:
        load_json(FAQ_FILE)
        load_json(TICKETS_FILE)

    except (FileNotFoundError, json.JSONDecodeError) as error:
        print(f"Data error: {error}")
        return

    show_commands()

    while True:
        text = input("\n> ").strip()

        if not text:
            show_commands()
            continue

        parts = text.split(maxsplit=1)

        command = parts[0].lower()
        argument = parts[1].strip() if len(parts) > 1 else ""

        try:
            if command == "exit":
                print("Goodbye!")
                break

            elif command == "commands":
                show_commands()

            elif command == "help":
                handle_help(argument)

            elif command == "report":
                handle_report()

            elif command == "status":
                handle_status(argument)

            else:
                print("Unknown command.")
                show_commands()

        except (FileNotFoundError, json.JSONDecodeError) as error:
            print(f"Data error: {error}")
            break


if __name__ == "__main__":
    main()


       

       
