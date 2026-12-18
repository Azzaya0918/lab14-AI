from validators import is_valid_email, password_strength
import pytest


# ---------------------------------------------------------------
# is_valid_email — хэвийн тохиолдол
# ---------------------------------------------------------------

@pytest.mark.parametrize("email", [
    "user@example.com",
    "a@b.co",
    "first.last@mail.example.org",
    "user123@sub.domain.mn",
    "x@y.z",
])
def test_email_valid_normal(email):
    assert is_valid_email(email) is True


# ---------------------------------------------------------------
# is_valid_email — зааг тохиолдол
# ---------------------------------------------------------------

def test_email_boundary_minimal_valid():
    # Хамгийн богино хүчинтэй хэлбэр: 1 тэмдэгт + @ + 1 тэмдэгт + . + 1 тэмдэгт
    assert is_valid_email("a@b.c") is True


def test_email_boundary_dot_right_after_at():
    # '@'-ийн дараа шууд '.' байгаа ч домэйнд '.' байна (спецификацаар)
    assert is_valid_email("a@.co") is True


def test_email_boundary_test_com_lookalike_domain():
    # test.com-той төстэй ч өөр домэйн тул хүлээж авна
    assert is_valid_email("user@mytest.com") is True
    assert is_valid_email("user@test.com.mn") is True
    assert is_valid_email("user@test.co") is True


def test_email_boundary_test_com_uppercase():
    # test.com домэйн том жижиг үсгээр бичигдсэн ч татгалзах ёстой
    assert is_valid_email("user@TEST.COM") is False


# ---------------------------------------------------------------
# is_valid_email — сөрөг тохиолдол
# ---------------------------------------------------------------

def test_email_negative_no_at():
    assert is_valid_email("userexample.com") is False


def test_email_negative_empty_string():
    assert is_valid_email("") is False


def test_email_negative_multiple_at():
    # Спецификац 1: '@' яг нэг байх ёстой
    assert is_valid_email("a@@b.com") is False
    assert is_valid_email("a@b@c.com") is False


def test_email_negative_no_dot_in_domain():
    # Спецификац 2: домэйнд дор хаяж нэг '.' байх ёстой
    assert is_valid_email("user@example") is False
    assert is_valid_email("user@localhost") is False


def test_email_negative_dot_only_before_at():
    # '.' нь зөвхөн '@'-ийн өмнө байгаа тул домэйнд '.' байхгүй
    assert is_valid_email("first.last@example") is False


def test_email_negative_empty_local_part():
    # Спецификац 3: '@'-ийн өмнөх хэсэг хоосон биш байх ёстой
    assert is_valid_email("@example.com") is False


def test_email_negative_test_com_domain():
    # Спецификац 4: test.com домэйныг хүлээж авахгүй
    assert is_valid_email("user@test.com") is False


def test_email_negative_only_at():
    assert is_valid_email("@") is False


# ---------------------------------------------------------------
# password_strength — хэвийн тохиолдол
# ---------------------------------------------------------------

def test_password_weak_normal():
    assert password_strength("abc") == "weak"
    assert password_strength("a1") == "weak"


def test_password_medium_only_letters():
    assert password_strength("abcdefgh") == "medium"
    assert password_strength("PasswordOnly") == "medium"


def test_password_medium_only_digits():
    assert password_strength("12345678") == "medium"
    assert password_strength("9876543210") == "medium"


def test_password_strong_normal():
    assert password_strength("abc12345") == "strong"
    assert password_strength("Passw0rdLong") == "strong"


# ---------------------------------------------------------------
# password_strength — зааг тохиолдол
# ---------------------------------------------------------------

def test_password_boundary_length_7_is_weak():
    assert password_strength("abc1234") == "weak"
    assert len("abc1234") == 7


def test_password_boundary_length_8_is_not_weak():
    assert password_strength("abc12345") == "strong"
    assert password_strength("abcdefgh") == "medium"
    assert password_strength("12345678") == "medium"
    assert len("abc12345") == 8


def test_password_boundary_length_7_digits_only_is_weak():
    assert password_strength("1234567") == "weak"


def test_password_boundary_length_7_letters_only_is_weak():
    assert password_strength("abcdefg") == "weak"


def test_password_boundary_empty_string():
    assert password_strength("") == "weak"


def test_password_boundary_one_digit_one_letter_at_length_8():
    # Дор хаяж нэг тоо БА нэг үсэг байхад хангалттай
    assert password_strength("a1111111") == "strong"
    assert password_strength("1aaaaaaa") == "strong"


# ---------------------------------------------------------------
# password_strength — сөрөг тохиолдол
# ---------------------------------------------------------------

def test_password_negative_only_symbols_long():
    # Тоо ч үсэг ч байхгүй тул 'strong' биш
    assert password_strength("!@#$%^&*") != "strong"
    assert password_strength("!@#$%^&*") == "medium"


def test_password_negative_symbols_with_digit_only():
    # Үсэг дутуу тул 'strong' биш
    assert password_strength("!!!!!!!1") == "medium"


def test_password_negative_symbols_with_letter_only():
    # Тоо дутуу тул 'strong' биш
    assert password_strength("!!!!!!!a") == "medium"


def test_password_negative_whitespace_only_long():
    assert password_strength("        ") == "medium"


def test_password_negative_short_but_has_digit_and_letter():
    # Урт < 8 бол тоо, үсэг байсан ч 'weak'
    assert password_strength("a1b2c3") == "weak"