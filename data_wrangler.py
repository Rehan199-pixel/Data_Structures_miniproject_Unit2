"""Clean simulated user records and demonstrate Python's core data structures."""
import re

CONFIG = (100, "Guest", "v1.2")
BANNED_DOMAINS = {"spam.test", "blocked.test"}
RAW_DATA = """
  Alice , ALICE@email.com , 24
  bob , , 30
  CHARLIE , charlie@email.com , 24
  alice, alice@email.com, 24
  dana , dana@spam.test , 29
  Eve , eve@work.test , 31
  Mallory, not-an-email, 27
  Frank, frank@email.com, not-an-age
  Grace, grace@email.com, -2
  broken row
"""


def valid_email(email):
    """Practical demo validation, not full RFC email or deliverability checking."""
    return re.fullmatch(r"[^@\s,]+@(?:[A-Za-z0-9](?:[A-Za-z0-9-]*[A-Za-z0-9])?\.)+[A-Za-z]{2,}", email) is not None


def clean_users(raw):
    """Return unique (name, email, age) tuples plus line-numbered diagnostics."""
    max_records, default_name, version = CONFIG  # Immutable tuple unpacking.
    users, issues, seen = [], [], set()
    for line_number, line in enumerate(raw.splitlines(), 1):
        if not line.strip():
            continue
        if len(users) >= max_records:
            issues.append(f"Line {line_number}: record limit ({max_records}) reached.")
            break
        parts = [part.strip() for part in line.split(',')]
        if len(parts) != 3:
            issues.append(f"Line {line_number}: expected name,email,age; skipped.")
            continue
        name, email, age_text = parts
        name = name.title() or default_name
        email = email.lower()
        try:
            age = int(age_text)
            if not 0 <= age <= 120:
                raise ValueError
        except ValueError:
            issues.append(f"Line {line_number}: age must be an integer from 0 to 120; skipped.")
            continue
        if email and not valid_email(email):
            issues.append(f"Line {line_number}: invalid email discarded; user retained.")
            email = ''
        record = (name, email, age)
        if record in seen:
            issues.append(f"Line {line_number}: duplicate record removed.")
            continue
        seen.add(record)
        users.append(record)  # First explicit list method.
    return users, issues


def analyze(users):
    names = [name for name, _, _ in users]
    names.sort()  # Second explicit list method.
    valid_names = [name for name, email, _ in users if valid_email(email)]
    domains = {email.split('@')[1] for _, email, _ in users if valid_email(email)}
    allowed_domains = domains.difference(BANNED_DOMAINS)
    banned_domains = domains.intersection(BANNED_DOMAINS)
    banned_users = [name for name, email, _ in users
                    if valid_email(email) and email.split('@')[1] in BANNED_DOMAINS]
    allowed_users = [name for name, email, _ in users
                     if valid_email(email) and email.split('@')[1] in allowed_domains]
    # Required name-keyed mapping: first record wins if distinct people share a name.
    ages = {}
    collisions = []
    for name, _, age in users:
        if name in ages:
            collisions.append(name)
        else:
            ages[name] = age
    over_25 = {name: age > 25 for name, age in ages.items()}
    return dict(names=names, valid_names=valid_names, domains=domains,
                allowed_domains=allowed_domains, banned_domains=banned_domains,
                banned_users=banned_users, allowed_users=allowed_users,
                ages=ages, over_25=over_25, collisions=collisions)


def main():
    max_records, default_name, version = CONFIG
    users, issues = clean_users(RAW_DATA)
    result = analyze(users)
    print(f"=== 1. String cleaning ({version}) ===")
    for name, email, age in users:
        print(f"{name:<10} | {email or '(no valid email)':<24} | age {age}")
    for issue in issues:
        print('Note:', issue)
    print('\n=== 2. Lists ===')
    print('Sorted names:', result['names'])
    print('Names with valid email:', result['valid_names'])
    print('\n=== 3. Immutable configuration tuple ===')
    print(f'Max records: {max_records}; default name: {default_name}; version: {version}')
    print('Version position via tuple.index():', CONFIG.index(version))
    print('\n=== 4. Set logic ===')
    for key in ('domains', 'allowed_domains', 'banned_domains'):
        print(f'{key}: {sorted(result[key])}')
    print('Users with banned domains:', result['banned_users'])
    print('Users with allowed email domains:', result['allowed_users'])
    print('\n=== 5. Dictionaries ===')
    for name, age in result['ages'].items():
        print(f"{name:<10} age={age:>3}; over 25: {result['over_25'][name]}")
    if result['collisions']:
        print('Name collisions (first age retained):', result['collisions'])
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
