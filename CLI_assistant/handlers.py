import functools
from models import AddressBook, Record


def input_error(func):
    @functools.wraps(func)
    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except ValueError as e:
            if str(e):
                return str(e)
            return "Give me name and phone please."
        except IndexError:
            return "Enter user name or required arguments."
        except KeyError as e:
            if str(e):
                return str(e).strip("'")
            return "Contact not found."
    return inner


@input_error
def add_contact(args, book: AddressBook):
    name, phone, *_ = args
    record = book.find(name)
    message = "Contact updated."
    if record is None:
        record = Record(name)
        book.add_record(record)
        message = "Contact added."
    if phone:
        record.add_phone(phone)
    return message


@input_error
def change_contact(args, book: AddressBook):
    name, old_phone, new_phone = args[0], args[1], args[2]
    record = book.find(name)
    
    if record is None:
        raise KeyError("Contact not found.")
    
    record.edit_phone(old_phone, new_phone)
    return "Contact updated."


@input_error
def show_phone(args, book: AddressBook):
    name = args[0]
    record = book.find(name)
    
    if record is None:
        raise KeyError("Contact not found.")
    
    return str(record)


def show_all(book: AddressBook):
    if not book.data:
        return "No contacts saved."
    
    result = []
    for record in book.data.values():
        result.append(str(record))
    return "\n".join(result)


@input_error
def add_birthday(args, book: AddressBook):
    name, birthday = args[0], args[1]
    record = book.find(name)
    
    if record is None:
        raise KeyError("Contact not found.")
    
    record.add_birthday(birthday)
    return "Birthday added."


@input_error
def show_birthday(args, book: AddressBook):
    name = args[0]
    record = book.find(name)
    
    if record is None:
        raise KeyError("Contact not found.")
    
    if record.birthday is None:
        return f"No birthday set for {name}."
    
    return f"{name}'s birthday: {record.birthday}"


@input_error
def birthdays(args, book: AddressBook):
    upcoming = book.get_upcoming_birthdays()
    if not upcoming:
        return "No upcoming birthdays for the next week."
    
    result = ["Upcoming birthdays:"]
    for item in upcoming:
        result.append(f"{item['name']}: {item['congratulation_date']}")
    return "\n".join(result)


@input_error
def delete_contact(args, book: AddressBook):
    name = args[0]
    if name not in book.data:
        raise KeyError("Contact not found.")
    
    book.delete(name)
    return "Contact deleted."
