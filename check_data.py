import csv
import re
import sys

EXPECTED_ROWS = 20
EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")  # TODO: энгийн зөв/буруу и-мэйлийг ялгах regex

def read_rows(path):
    """Мөр бүрийг (мөрийн_дугаар, dict) хэлбэрээр буцаа. Толгой = 1 мөр."""
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        return [(i, row) for i, row in enumerate(reader, start=2)]

def check_row_count(rows):
    problems = []
    if len(rows) != EXPECTED_ROWS:
        problems.append(f"Мөрийн тоо: {len(rows)} (хүлээгдэх {EXPECTED_ROWS})")
    return problems

def check_duplicate_emails(rows):
    problems = []
    seen = {}
    for n, row in rows:
        email = (row.get("email") or "").strip().lower()
        if email:
            seen.setdefault(email, []).append(n)
    for email, nums in seen.items():
        if len(nums) > 1:
            problems.append(f"Мөр {', '.join(map(str, nums))}: {email} давхардсан")
    return problems

def check_email_format(rows):
    problems = []
    for n, row in rows:
        email = (row.get("email") or "").strip()
        if email == "":
            continue  # хоосон талбарыг check_empty_fields мэдээлнэ
        if not EMAIL_RE.match(email):
            problems.append(f"Мөр {n}: {email} — и-мэйлийн формат буруу")
    return problems

def check_age_range(rows):
    problems = []
    for n, row in rows:
        raw = (row.get("age") or "").strip()
        if raw == "":
            continue  # хоосон талбарыг check_empty_fields мэдээлнэ
        try:
            age = int(raw)
        except ValueError:
            problems.append(f"Мөр {n}: age={raw} — тоо биш")
            continue
        if not (0 < age < 120):
            problems.append(f"Мөр {n}: age={age} — мужаас гадуур")
    return problems

def check_empty_fields(rows):
    problems = []
    for n, row in rows:
        for col, val in row.items():
            if val is None or (isinstance(val, str) and val.strip() == ""):
                problems.append(f"Мөр {n}: {col} хоосон")
    return problems

def main():
    path = sys.argv[1]
    rows = read_rows(path)
    problems = []
    for check in (check_row_count, check_duplicate_emails, check_email_format,
                  check_age_range, check_empty_fields):
        problems += check(rows)
    for p in problems:
        print(p)
    print(f"Нийт асуудал: {len(problems)}")
    sys.exit(1 if problems else 0)

if __name__ == "__main__":
    main()