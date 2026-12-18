## AI #1: Claude (Sonnet 5.5), 2026-12-18
### Prompt
Playwright тестийн локатор эвдэрсэн. Хуучин локатор: page.locator('#loginBtn').
Хуудас шинэчлэгдэж id алга болсон. Шинэ хуудасны DOM:

<header><h1>Тавтай морил</h1></header>
<main>
  <form class="auth-form">
    <div class="field"><input name="user_email" type="email" placeholder="И-мэйл хаяг"></div>
    <div class="field"><input name="user_password" type="password" placeholder="Нууц үг"></div>
    <button class="btn btn-primary" type="submit">Нэвтрэх</button>
  </form>
</main>

Эвдэрсэн #loginBtn локаторын оронд шинэ локатор санал болго.
Итгэлцлийн үндэслэлээ тайлбарла (хэр найдвартай, хэзээ дахин эвдэрч болох).

### Хариулт

Санал болгож буй локатор (хамгийн тохиромжтой нь):

page.locator('form.auth-form button[type="submit"]')

Итгэлцэл: ойролцоогоор 85%.

Үндэслэл:
- Формд зөвхөн нэг submit товч байгаа тул тодорхой (strict mode алдаа гарахгүй).
- type="submit" нь товчний үүргийг илэрхийлдэг тул загварын класс
  (btn, btn-primary)-аас илүү тогтвортой.
- form.auth-form нь локаторыг нэг формд хязгаарлана.

Эрсдэл:
- "auth-form" класс нь загварын нэр тул дахин шинэчлэхэд нэрлэлт өөрчлөгдөж болно.
- Хуудсанд өөр submit товчтой форм нэмэгдвэл (жишээ нь хайлтын форм)
  form.auth-form-оор хязгаарласан тул нөлөөлөхгүй, харин классыг нь солиход эвдэрнэ.

Өөр сонголтууд:
- page.locator('.btn-primary') — 60%, өөр "primary" товч нэмэгдвэл давхцана.
- page.locator('button[type="submit"]') — 75%, хуудсанд өөр submit нэмэгдвэл давхцана.
- page.getByRole('button', { name: 'Нэвтрэх' }) — 92%, товчний үзэгдэх нэр
  өөрчлөгдөхөөс бусад үед тогтвортой (санамж: энэ нь семантик локатор).