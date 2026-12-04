# Задание 1: Поиск записей в файле логов


def find_log_entries(entry_type):
    with open("data_test/application.log", "r") as file:
        for line in file:
            if f"[{entry_type}]" in line:
                print(line.strip())


find_log_entries("ERROR")


# Задание 2: Генератор талонов для автосервиса


def service_tickets(total):
    for n in range(1, total + 1):
        yield f"Талон №{n}"


tickets = service_tickets(3)

print(next(tickets))

for ticket in tickets:
    print(ticket)
