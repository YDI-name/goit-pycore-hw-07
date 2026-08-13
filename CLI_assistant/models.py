from collections import UserDict
from datetime import datetime, timedelta


class Field:
    def __init__(self, value):
        self.value = value

    def __str__(self):
        return str(self.value)


class Name(Field):
    pass


class Phone(Field):
    def __init__(self, value):
        if not self.validate(value):
            raise ValueError("Phone number must contain exactly 10 digits.")
        super().__init__(value)

    @staticmethod
    def validate(phone_number):
        return len(phone_number) == 10 and phone_number.isdigit()


class Birthday(Field):
    def __init__(self, value):
        try:
            # Перевіряємо формат та перетворюємо рядок у datetime.date
            self.value = datetime.strptime(value, "%d.%m.%Y").date()
        except ValueError:
            raise ValueError("Invalid date format. Use DD.MM.YYYY")

    def __str__(self):
        return self.value.strftime("%d.%m.%Y")


class Record:
    def __init__(self, name):
        self.name = Name(name)
        self.phones = []
        self.birthday = None

    def add_phone(self, phone_number):
        phone = Phone(phone_number)
        self.phones.append(phone)

    def remove_phone(self, phone_number):
        phone_to_remove = self.find_phone(phone_number)
        if phone_to_remove:
            self.phones.remove(phone_to_remove)

    def edit_phone(self, old_phone, new_phone):
        new_phone_obj = Phone(new_phone)
        phone_to_edit = self.find_phone(old_phone)
        
        if not phone_to_edit:
            raise KeyError(f"Phone number {old_phone} not found.")
            
        index = self.phones.index(phone_to_edit)
        self.phones[index] = new_phone_obj

    def find_phone(self, phone_number):
        for phone in self.phones:
            if phone.value == phone_number:
                return phone
        return None

    def add_birthday(self, birthday_string):
        self.birthday = Birthday(birthday_string)

    def __str__(self):
        bday_str = f", birthday: {self.birthday}" if self.birthday else ""
        phones_str = "; ".join(p.value for p in self.phones)
        return f"Contact name: {self.name.value}, phones: {phones_str}{bday_str}"


class AddressBook(UserDict):
    def add_record(self, record: Record):
        self.data[record.name.value] = record

    def find(self, name: str) -> Record:
        return self.data.get(name)

    def delete(self, name: str):
        if name in self.data:
            del self.data[name]

    def get_upcoming_birthdays(self):
        today = datetime.today().date()
        upcoming_birthdays = []

        for record in self.data.values():
            if record.birthday is None:
                continue

            birthday = record.birthday.value
            # Переносимо день народження на поточний рік
            birthday_this_year = birthday.replace(year=today.year)

            # Якщо день народження вже минув у цьому році, розглядаємо наступний рік
            if birthday_this_year < today:
                birthday_this_year = birthday_this_year.replace(year=today.year + 1)

            # Обчислюємо різницю в днях
            days_until_birthday = (birthday_this_year - today).days

            # Перевіряємо, чи потрапляє у вікно 7 днів (включаючи сьогодні)
            if 0 <= days_until_birthday <= 7:
                congratulation_date = birthday_this_year

                # Якщо припадає на вихідні, переносимо на понеділок
                if congratulation_date.weekday() == 5:  # Субота
                    congratulation_date += timedelta(days=2)
                elif congratulation_date.weekday() == 6:  # Неділя
                    congratulation_date += timedelta(days=1)

                upcoming_birthdays.append({
                    "name": record.name.value,
                    "congratulation_date": congratulation_date.strftime("%d.%m.%Y")
                })

        return upcoming_birthdays
