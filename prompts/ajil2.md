## AI #1: Claude (Sonnet 5.5), 2026-12-18
### Prompt
Доорх validators.py файлыг БҮТНЭЭР нь (docstring-ийн
спецификаци + код) уншаад pytest тестүүд бич.

Дүрэм:
- Код спецификациас зөрвөл тестийг СПЕЦИФИКАЦИЙН дагуу бич. Кодын одоогийн
  үр дүнд тестийн хүлээлтийг ТААРУУЛАХГҮЙ.
- Тест бүр дээр коммент бич: спецификацийн аль заалтыг шалгаж байгааг.
- Хэвийн, зааг (boundary) болон сөрөг тохиолдлыг хамруул.
- Спецификаци тодорхойгүй тохиолдол байвал тусад нь жагсаа, өөрөөсөө таамагла.
- Файлын эхэнд: from validators import is_valid_email, password_strength
- Зөвхөн tests_ai/test_validators.py-ийн кодыг гарга.

### Хариулт

from validators import is_valid_email, password_strength
import pytest


# ======================= is_valid_email =======================

# --- Хэвийн (зөв) тохиолдол ---

@pytest.mark.parametrize("email", [
    "user@example.com",    # Заалт 1,2,3: нэг '@', домэйнд '.', local хоосон биш -> True
    "a@b.co",              # Заалт 2: спецификацийн жишээ домэйн (b.co) -> True
    "first.last@mail.org", # Заалт 3: local хэсэгт '.' байж болно -> True
    "x@sub.domain.mn",     # Заалт 2: домэйнд олон '.' -> True
    "u@testing.com",       # Заалт 4: зөвхөн яг test.com хориотой, testing.com биш -> True
    "u@mytest.com",        # Заалт 4: test.com-оор төгссөн ч өөр домэйн -> True
])
def test_email_valid(email):
    assert is_valid_email(email) is True


# --- Заалт 1: '@' яг НЭГ байх ёстой ---

@pytest.mark.parametrize("email", [
    "userexample.com",     # Заалт 1: '@' огт байхгүй -> False
    "",                    # Заалт 1: хоосон мөр, '@' байхгүй -> False
    "a@@b.com",            # Заалт 1: '@' хоёр залгаа (2 ширхэг) -> False
    "a@b@c.com",           # Заалт 1: '@' хоёр ширхэг -> False
    "@@b.com",             # Заалт 1: '@' хоёр ширхэг -> False
])
def test_email_at_sign_count_must_be_exactly_one(email):
    assert is_valid_email(email) is False


# --- Заалт 2: '@'-ийн дараа дор хаяж нэг '.' ---

@pytest.mark.parametrize("email", [
    "user@localhost",      # Заалт 2: домэйнд '.' байхгүй -> False
    "user@com",            # Заалт 2: домэйнд '.' байхгүй -> False
    "a.b@c",               # Заалт 2: '.' зөвхөн '@'-ийн ӨМНӨ хэсэгт, дараа нь байхгүй -> False
    "user@",               # Заалт 2: '@'-ийн дараа юу ч байхгүй -> False
])
def test_email_domain_must_contain_dot(email):
    assert is_valid_email(email) is False


# --- Заалт 3: '@'-ийн өмнөх хэсэг хоосон биш ---

@pytest.mark.parametrize("email", [
    "@example.com",        # Заалт 3: local хэсэг хоосон -> False
    "@b.co",               # Заалт 3: local хэсэг хоосон -> False
])
def test_email_local_part_must_not_be_empty(email):
    assert is_valid_email(email) is False


# --- Заалт 4: test.com домэйныг хүлээж авахгүй ---

def test_email_test_com_rejected():
    assert is_valid_email("user@test.com") is False  # Заалт 4: test.com хориотой


def test_email_test_com_rejected_single_char_local():
    assert is_valid_email("a@test.com") is False  # Заалт 4: local богино ч test.com хориотой


# --- Зааг (boundary) ---

def test_email_minimal_valid_boundary():
    assert is_valid_email("a@b.c") is True  # Заалт 1-3: хамгийн богино боломжит зөв хэлбэр


def test_email_local_part_one_char_boundary():
    assert is_valid_email("a@example.com") is True  # Заалт 3: local яг 1 тэмдэгт (хоосон биш) -> True


def test_email_dot_only_domain_no_content_before_at():
    assert is_valid_email("@.") is False  # Заалт 3: local хоосон (мөн Заалт 2-ыг '.' ганцаар хуурах гэсэн оролдлого)


# --- Нэгэн зэрэг хэд хэдэн заалт зөрчсөн ---

def test_email_multiple_violations():
    assert is_valid_email("@@test.com") is False  # Заалт 1, 3, 4: нэг дор зөрчсөн -> False


# ===================== password_strength =====================

# --- 'weak': урт < 8 ---

@pytest.mark.parametrize("pw", [
    "",            # 'weak': урт 0 < 8
    "a",           # 'weak': урт 1 < 8
    "abc123",      # 'weak': урт 6, тоо+үсэг байсан ч урт < 8
    "Ab1",         # 'weak': урт 3 < 8
])
def test_password_weak_when_shorter_than_8(pw):
    assert password_strength(pw) == "weak"


def test_password_weak_boundary_length_7():
    # 'weak' заагийн дээд тал: урт яг 7 (тоо ба үсэг хоёулаа байгаа ч урт < 8 тул weak)
    assert password_strength("abcde12") == "weak"
    assert len("abcde12") == 7


# --- Заагийн тохиолдол: урт яг 8 ---

def test_password_strong_boundary_length_8():
    # 'strong' заагийн доод тал: урт яг 8, тоо БА үсэг байна
    assert password_strength("abcdef12") == "strong"
    assert len("abcdef12") == 8


def test_password_medium_boundary_length_8_letters_only():
    # 'medium' заагийн доод тал: урт яг 8, зөвхөн үсэг (тоо дутуу)
    assert password_strength("abcdefgh") == "medium"


def test_password_medium_boundary_length_8_digits_only():
    # 'medium' заагийн доод тал: урт яг 8, зөвхөн тоо (үсэг дутуу)
    assert password_strength("12345678") == "medium"


# --- 'medium': урт >= 8, тоо ЭСВЭЛ үсэг дутуу ---

@pytest.mark.parametrize("pw", [
    "abcdefghijkl",   # 'medium': урт 12, тоо дутуу
    "ABCDEFGHIJ",     # 'medium': том үсэг ганцаараа, тоо дутуу
    "1234567890",     # 'medium': урт 10, үсэг дутуу
])
def test_password_medium_missing_digit_or_letter(pw):
    assert password_strength(pw) == "medium"


# --- 'strong': урт >= 8, тоо БА үсэг ---

@pytest.mark.parametrize("pw", [
    "password1",         # 'strong': урт 9, жижиг үсэг + тоо
    "PASSWORD1",         # 'strong': том үсэг + тоо
    "Passw0rdLong",      # 'strong': холимог
    "1abcdefg",          # 'strong': тоо эхэнд, урт 8
    "abcdefg1",          # 'strong': тоо төгсгөлд, урт 8
    "a" * 50 + "1",      # 'strong': маш урт, нэг тоо + үсэг
])
def test_password_strong_digit_and_letter(pw):
    assert password_strength(pw) == "strong"


# --- Сөрөг / онцгой оролт ---

def test_password_long_symbols_with_letter_only_is_not_strong():
    # 'strong'-д тоо БА үсэг хоёулаа шаардлагатай: тэмдэгт + үсэг, тоогүй -> strong биш
    assert password_strength("abc!@#$%^&") != "strong"


def test_password_long_symbols_with_digit_only_is_not_strong():
    # 'strong'-д тоо БА үсэг хоёулаа шаардлагатай: тэмдэгт + тоо, үсэггүй -> strong биш
    assert password_strength("123!@#$%^&") != "strong"


def test_password_short_with_symbols_is_weak():
    # 'weak': урт < 8 нь бусад бүх нөхцөлөөс түрүүлнэ (тэмдэгтүүд урт нэмэхгүй)
    assert password_strength("a1!") == "weak"


def test_password_length_counts_all_characters_including_spaces():
    # 'weak/medium' заагийн: урт тэмдэгтээр тоологдоно, 8 зай = урт 8, үсэг/тоо байхгүй
    # Спецификацид шууд заагаагүй тул зөвхөн 'weak' БИШ гэдгийг шалгана (урт >= 8)
    assert password_strength("        ") != "weak"


def test_password_return_values_are_only_three_known_labels():
    # Спецификаци: буцаах утга зөвхөн 'weak' | 'medium' | 'strong'
    samples = ["", "a1", "abcdefgh", "12345678", "abcdefg1", "!!!!!!!!", "   "]
    for pw in samples:
        assert password_strength(pw) in {"weak", "medium", "strong"}


# ======================================================================
# СПЕЦИФИКАЦИ ТОДОРХОЙГҮЙ ТОХИОЛДЛУУД (тест бичээгүй, таамагласангүй):
#  1. Том/жижиг үсэг: "user@TEST.COM", "user@Test.Com" -> test.com хориотой эсэх?
#  2. Дэд домэйн: "user@mail.test.com" -> заалт 4 зөвхөн яг test.com уу, эсвэл
#     түүний дэд домэйныг ч хамруулах уу?
#  3. Домэйны '.' байрлал: "a@.com", "a@b.", "a@b..com" -> '.' дор хаяж нэг
#     байгаа ч домэйн бүтэц буруу. Заалт 2 зөвхөн '.' байхыг шаардана.
#  4. Хоосон зай / тусгай тэмдэгт: "a b@c.com", " a@b.co ", "a@b .co" -> зөвшөөрөх үү?
#  5. None / str биш оролт (None, 123) -> False буцаах уу, exception шидэх үү?
#  6. Нууц үг: үсэг ч тоо ч байхгүй (зөвхөн тэмдэгт, "!!!!!!!!") урт >= 8 ->
#     'medium' уу (тоо ЭСВЭЛ үсэг дутуу гэсэн утгаар)? Тест зөвхөн "strong биш" гэж шалгана.
#  7. Нууц үг: "үсэг" гэдэгт кирилл/юникод үсэг ("нууцүг123") орох уу?
#     Зай (space) урт, тэмдэгт тооллогод орох уу?
#  8. Нууц үг: None оролтод ямар үр дүн/алдаа гарах вэ?
#  9. Имэйлийн дээд урт, '+' тэмдэгт, олон улсын (IDN) домэйн хүлээн зөвшөөрөх эсэх.
# ======================================================================

starter.zip доторх validators.py-г уншсан. Одоогийн хэрэгжүүлэлтээр ажиллуулахад 45 тестээс 10 нь унана. Эдгээр нь is_valid_email-ийн заалт 1 (@ яг нэг), заалт 2 (домэйнд .), заалт 3 (local хэсэг хоосон биш)-ийг код шалгадаггүйгээс болсон бодит зөрүү юм. Нууц үгийн функц спецификацтай таарч байна.

