def average_age(records):
    """Średni wiek z listy rekordów {'age': ...}. Pusta lista -> ValueError."""
    if not records:
        raise ValueError('records must not be empty')
    total = 0
    for record in records:
        total += record['age']
    return total / len(records)   # było: len(record) – długość ostatniego słownika


if __name__ == '__main__':
    sample = [
        {'name': 'Anna', 'age': 21},
        {'name': 'Piotr', 'age': 23},
        {'name': 'Maria', 'age': 25},
    ]
    print(average_age(sample))   # 23.0
