"""Проверка формата электронной почты и российского номера телефона."""

import argparse
import re


def validate_email(email: str) -> bool:
    """Проверить формат адреса с доменом и буквенным суффиксом."""
    atom = r"[a-zA-Z0-9_+-]+"
    label = r"[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?"
    pattern = rf"{atom}(?:\.{atom})*@(?:{label}\.)+[a-zA-Z]{{2,63}}"
    return bool(re.fullmatch(pattern, email))


def validate_phone(phone: str) -> bool:
    """Проверить номер с кодом 7 или +7 и десятью цифрами."""
    cleaned = phone.replace("-", "").replace(" ", "")
    return bool(re.fullmatch(r"\+?7[0-9]{10}", cleaned))


def main() -> int:
    parser = argparse.ArgumentParser(description="Проверка формата контактных данных")
    parser.add_argument("kind", choices=("email", "phone"), help="тип контакта")
    parser.add_argument("value", help="адрес или номер")
    args = parser.parse_args()
    validators = {"email": validate_email, "phone": validate_phone}
    valid = validators[args.kind](args.value)
    print("Корректный формат" if valid else "Некорректный формат")
    return 0 if valid else 1


if __name__ == "__main__":
    raise SystemExit(main())
