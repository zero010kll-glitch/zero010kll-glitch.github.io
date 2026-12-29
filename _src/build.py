import pathlib
here = pathlib.Path(__file__).parent
root = here.parent
tpl = (here / 'template.html').read_text(encoding='utf-8')

NAMES = {'en': ['Sonya', 'Nika', 'Viktor', 'Leo'], 'uk': ['Соня', 'Ніка', 'Віктор', 'Лео'], 'ru': ['Соня', 'Ника', 'Виктор', 'Лео']}
S, N, V, L, X = 0, 1, 2, 3, None

FILM = [
 ('car', [
  (L, '...Is everyone okay?', '...Усі цілі?', '...Все целы?'),
  (N, "Alive. I'll kill you later.", 'Живі. Уб’ю тебе потім.', 'Живы. Убью тебя потом.'),
  (V, 'Turn the engine off. ...Ah. It did that itself.', 'Глуши двигун. ...А. Він уже сам.', 'Глуши двигатель. ...А. Он уже сам.')]),
 ('home', [
  (S, 'Leo... whose fence is this?', 'Лео... а чий це паркан?', 'Лео... а чей это забор?'),
  (V, "That's somebody's fence. So somebody lives here.", 'Паркан чийсь. Значить, тут хтось живе.', 'Забор чей-то. Значит, тут кто-то живёт.')]),
 ('wound', [(X, 'Everyone is wounded. Find a first aid kit while there is still time.', 'Усі поранені. Знайди аптечку, поки є час.', 'Все ранены. Найди аптечку, пока есть время.')]),
 ('hide', [(X, 'Noise gives you away. You can wait it out under a bed.', 'Шум тебе видає. Під ліжком можна перечекати.', 'Шум тебя выдаёт. Под кроватью можно переждать.')]),
 ('door', [(X, 'The car can be repaired. Or you can hold out until morning.', 'Машину можна полагодити. Або протриматися до ранку.', 'Машину можно починить. Или продержаться до утра.')]),
 ('road3', [
  (V, "Sonya's not here yet.", 'Соні ще нема.', 'Сони ещё нет.'),
  (N, 'We waited three minutes.', 'Ми чекали три хвилини.', 'Мы ждали три минуты.'),
  (L, 'Wait three more.', 'Почекай ще три.', 'Подожди ещё три.')]),
 ('road2', [(N, "Viktor's not here yet.", 'Віктора ще нема.', 'Виктора ещё нет.')]),
 ('road1', [(L, 'Guys?.. Guys!', 'Народ?.. Народ!', 'Народ?.. Народ!')]),
 ('road0', [(L, 'I just wanted to save us forty minutes.', 'Я ж просто хотів зекономити сорок хвилин.', 'Я же просто хотел сэкономить сорок минут.')]),
]

T = {
 'en': dict(path='', title='SOFO: Online Horror Co-op', langs='Language',
  desc='First-person survival horror for Android. Online for 2 to 4 players, or alone offline.',
  sub='Online survival horror for 2 to 4 players', get='Get it on Google Play', small='Free. Android 10 and newer. 18+', begin='How it started',
  about='You can play with friends or alone, without internet. There are seven endings, and your nicknames appear in them.',
  warn='This is body horror for adults: blood, open wounds, deaths on screen, sudden scares and loud sounds.', privacy='Privacy policy'),
 'uk': dict(path='uk/', title='SOFO: Онлайн горор з друзями', langs='Мова',
  desc='Горор на виживання від першої особи для Android. Онлайн для 2–4 гравців або самому без інтернету.',
  sub='Онлайн-горор на виживання для 2–4 гравців', get='Завантажити в Google Play', small='Безкоштовно. Android 10 і новіші. 18+', begin='Як усе почалося',
  about='Грати можна з друзями або самому, без інтернету. Фіналів сім, і у фінальних сценах з’являються ваші ніки.',
  warn='Це боді-горор для дорослих: кров, відкриті рани, смерть у кадрі, раптові лякаючі моменти й гучні звуки.', privacy='Політика приватності'),
 'ru': dict(path='ru/', title='SOFO: Онлайн хоррор с друзьями', langs='Язык',
  desc='Хоррор на выживание от первого лица для Android. Онлайн для 2–4 игроков или одному без интернета.',
  sub='Онлайн-хоррор на выживание для 2–4 игроков', get='Скачать в Google Play', small='Бесплатно. Android 10 и новее. 18+', begin='Как всё началось',
  about='Играть можно с друзьями или одному, без интернета. Финалов семь, и в финальных сценах появляются ваши ники.',
  warn='Это боди-хоррор для взрослых: кровь, открытые раны, смерть в кадре, внезапные пугающие моменты и громкие звуки.', privacy='Политика конфиденциальности'),
}
LINKS = [('en', '/', 'EN'), ('uk', '/uk/', 'УКР'), ('ru', '/ru/', 'РУС')]

def frame(k, first):
    extra = 'fetchpriority="high"' if first else 'fetchpriority="low" decoding="async"'
    return (f'<picture class="{k}{" on" if first else ""}"><source media="(max-aspect-ratio:5/8)" srcset="/img/{k}-m.webp">'
            f'<img src="/img/{k}.webp" alt="" {extra}></picture>')

keys = ['road4'] + [k for k, _ in FILM] + ['river']
for n, (lang, t) in enumerate(T.items()):
    play = f'https://play.google.com/store/apps/details?id=com.zerozcx.sofohorror&amp;hl={lang}'
    get = f'<a class="main" href="{play}">{t["get"]}</a>'
    scenes = [f'<section class="scene menu now">\n<h1><img src="/img/logo.webp" width="811" height="251" alt="SOFO"></h1>\n<p class="sub">{t["sub"]}</p>\n'
              f'<div class="words">{get}<a href="#s1">{t["begin"]}</a><p class="small">{t["small"]}</p></div>\n</section>']
    for i, (k, lines) in enumerate(FILM):
        body = ''.join('<p>' + (f'<b class="c{l[0]}">{NAMES[lang][l[0]]}:</b> ' if l[0] is not None else '') + l[n + 1] + '</p>' for l in lines)
        scenes.append(f'<section class="scene sub-lines{" alone" if k == "road0" else ""}" id="s{i + 1}">{body}</section>')
    scenes.append(f'<section class="scene last">\n<div class="about"><p>{t["about"]}</p><p>{t["warn"]}</p></div>\n<div class="words">{get}'
                  f'<a href="https://www.tiktok.com/@zeroczx_official">TikTok</a><a href="https://t.me/zeroczx">Telegram</a>'
                  f'<a href="/privacy-policy/">{t["privacy"]}</a><a class="mail" href="mailto:zero010kll@gmail.com">zero010kll@gmail.com</a></div>\n</section>')
    v = dict(t, lang=lang, scenes='\n'.join(scenes), frames='\n'.join(frame(k, i == 0) for i, k in enumerate(keys)),
             links=''.join(f'<a href="{h}" lang="{l}"' + (' aria-current="page"' if l == lang else '') + f'>{x}</a>' for l, h, x in LINKS))
    out = tpl
    for k, x in v.items():
        out = out.replace('{' + k + '}', x)
    d = root / t['path']
    d.mkdir(exist_ok=True)
    (d / 'index.html').write_text(out, encoding='utf-8', newline='\n')
