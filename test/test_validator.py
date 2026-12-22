from validator import validate_email, validate_phone, validate_snils


def test_validate_email():
    assert validate_email("test@example.com")
    assert not validate_email("invalid")


def test_validate_phone():
    assert validate_phone("+79991234567")
    assert not validate_phone("89991234567")
    assert not validate_phone("+7999123")


def test_validate_snils():
    assert validate_snils("11223344595")
    assert validate_snils("001-001-999 65")
    assert not validate_snils("123")
    assert not validate_snils("123456789012")
    assert not validate_snils("abcdefghijk")
    assert not validate_snils("11223344500")
