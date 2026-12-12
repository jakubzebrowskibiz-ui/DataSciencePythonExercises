"""Lab 02 – Python dla Data Science i weryfikacja kodu od AI."""
import re

# --- część A ---
def moving_average(xs, k):
    """Średnia krocząca z oknem k. Zwraca listę długości len(xs)-k+1.

    Gdy k > len(xs) lub k < 1 -> ValueError.
    moving_average([1, 2, 3, 4], 2) == [1.5, 2.5, 3.5]
    """
    if k < 1 or k > len(xs):
        raise ValueError(f"k musi być w zakresie 1..{len(xs)}, dostano {k}")
    # len(xs) - k + 1 okien (w kodzie z AI brakowało "+ 1")
    return [sum(xs[i:i + k]) / k for i in range(len(xs) - k + 1)]


def flatten(nested):
    """Spłaszcz dowolnie zagnieżdżone listy/krotki do płaskiej listy.

    Łańcuchy znaków traktuj jako wartości atomowe.
    flatten([1, [2, (3, "ab")], []]) == [1, 2, 3, "ab"]
    """
    out = []
    # stos iteratorów zamiast rekurencji: brak limitu głębokości zagnieżdżenia
    stack = [iter(nested)]
    while stack:
        for item in stack[-1]:
            if isinstance(item, (list, tuple)):
                stack.append(iter(item))
                break
            out.append(item)
        else:
            stack.pop()
    return out


# --- część B ---
_LOG_RE = re.compile(
    r"(\d{4}-\d{2}-\d{2}) (\d{2}:\d{2}:\d{2}) ([A-Z]+) \[([^\[\]]+)\] (.+)"
)


def parse_log_line(line):
    """Sparsuj linię logu 'YYYY-MM-DD HH:MM:SS LEVEL [modul] wiadomość'.

    Zwróć dict z kluczami: date, time, level, module, message.
    Gdy format niepoprawny -> zwróć None.
    """
    if not isinstance(line, str):
        return None
    m = _LOG_RE.fullmatch(line.strip())
    if m is None:
        return None
    date, time, level, module, message = m.groups()
    return {"date": date, "time": time, "level": level,
            "module": module, "message": message}


def group_by_key(rows, key):
    """Zgrupuj listę słowników po wartości klucza `key`.

    Zwróć dict {wartość: [wiersze...]} z zachowaniem kolejności wejścia.
    Wiersze bez klucza pomiń.
    """
    groups = {}
    for row in rows:
        if key in row:
            groups.setdefault(row[key], []).append(row)
    return groups
