# Manual Tests

## Test 1: Startup Commands
- **Input:** `python3 main.py`
- **Expected Result:** The command list is displayed.
- **Actual Result:** The available commands (`help`, `report`, `status`, `commands`, and `exit`) are displayed correctly.
- **Status:** PASS

## Test 2: Successful FAQ Search
- **Input:** `help pwd`
- **Expected Result:** The related question and answer are displayed.
- **Actual Result:** The matching `pwd` question and answer are displayed.
- **Status:** PASS

## Test 3: Uppercase and Extra Spaces
- **Input:** `   HELP   CPU   `
- **Expected Result:** The command is recognized regardless of letter case, and extra spaces are ignored.
- **Actual Result:** The matching CPU question and answer are displayed correctly.
- **Status:** PASS

## Test 4: Unsuccessful FAQ Search
- **Input:** `help somethingnotfound`
- **Expected Result:** The following message is displayed:
  `پاسخ مرتبط پیدا نشد؛ برای ثبت مشکل از report استفاده کنید`
- **Actual Result:** The expected message is displayed correctly.
- **Status:** PASS

## Test 5: Help Without Search Text
- **Input:** `help`
- **Expected Result:** The usage instruction is displayed.
- **Actual Result:** `Usage: help <search text>` is displayed.
- **Status:** PASS

## Test 6: Create a Ticket
- **Input:** `report`, followed by a title and a description.
- **Expected Result:** The ticket is saved and its ID is displayed.
- **Actual Result:** The ticket is created successfully, and its new ID is displayed.
- **Status:** PASS

## Test 7: Empty Ticket Fields
- **Input:** `report`, followed by an empty title and an empty description.
- **Expected Result:** The program rejects empty fields and asks the user to enter them again.
- **Actual Result:** The messages `Title cannot be empty.` and `Description cannot be empty.` are displayed, and the program asks for the fields again.
- **Status:** PASS

## Test 8: Existing Ticket
- **Input:** `status 1`
- **Expected Result:** The ticket title, description, and status are displayed.
- **Actual Result:** The ticket details are displayed correctly with status `Open`.
- **Status:** PASS

## Test 9: Invalid Ticket ID
- **Input:** `status`, `status abc`, `status 9999`
- **Expected Result:** A clear message is displayed for missing, non-numeric, or nonexistent ticket IDs, and the program continues running.
- **Actual Result:** The program displays `Usage: status <ticket id>`, `Ticket ID must be a number.`, and `Ticket not found.` respectively.
- **Status:** PASS

## Test 10: Persistence and Unique IDs
- **Input:** Restart the program, check an existing ticket, and then create a new ticket.
- **Expected Result:** Existing tickets remain saved, and the new ticket receives a unique ID.
- **Actual Result:** The existing ticket was found after restarting the program, and the new ticket received the next available ID.
- **Status:** PASS

## Test 11: Empty and Unknown Commands
- **Input:** Press Enter without typing anything, enter `unknown`, and enter `commands`.
- **Expected Result:** The command list is displayed for empty and unknown input. The `commands` command also displays the available commands.
- **Actual Result:** The command list is displayed correctly for all three inputs, and the program continues running.
- **Status:** PASS

## Test 12: Missing Files and Invalid JSON
- **Input:** Start the program without `tickets.json`, without `faq.json`, and with invalid JSON in each file.
- **Expected Result:** Without `tickets.json`, the program starts normally with an empty ticket list. If `faq.json` is missing or either JSON file contains invalid JSON, an error is displayed and the program stops.
- **Actual Result:** Without `tickets.json`, the program started normally and a new ticket was created with ID `1`. Missing `faq.json` and invalid JSON files displayed a `Data error` message, and the program stopped.
- **Status:** PASS

---

## Test Summary
- **Total Tests:** 12
- **Passed:** 12
- **Failed:** 0

**Overall Result: PASS**