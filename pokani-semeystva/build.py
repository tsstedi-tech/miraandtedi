"""Builds the family invitations: one A5 card per family, and an A4 sheet with both cards for cutting.

Usage: python3 build.py <fonts_inline.css> <defs.svg> <seal.svg>
"""
import sys, os

here = os.path.dirname(os.path.abspath(__file__))
fonts, defs, seal = (open(p).read() for p in sys.argv[1:4])
seal = seal.replace('class="seal"', 'class="seal"', 1)
tpl = open(os.path.join(here, 'template.html')).read()

FAMILIES = ['Савови', 'Илиеви']

# What each family put up with: the upbringing line differs per family.
ENDURED = {
    'Савови': 'изтърпяхте безсънните нощи, „само още пет минутки“ и безбройните „Кога ще се прибереш?“',
    'Илиеви': 'изтърпяхте безсънните нощи, безбройните ми притеснения за тестовете по математика '
              'и хилядите пъти, в които ме уверявахте, че ще се справя',
}

CORNERS = ''.join(f'<svg class="corner {c}"><use href="#corner"/></svg>' for c in ('tl', 'tr', 'bl', 'br'))


def card(family):
    return f'''
<section class="card">
  <div class="frame"></div>{CORNERS}
  <div class="content">
    <div class="kicker">Скъпо семейство</div>
    <h1>{family}</h1>
    <svg class="divider"><use href="#div"/></svg>
    <p class="intro">Решихме да си кажем „Да“ – и то два пъти, за да сме съвсем сигурни.</p>
    <p>Вие ме отгледахте с много обич, търпение и (понякога) нерви – {ENDURED[family]}. Всичко, което съм днес, дължа на вас.
    Сега е мой ред да поема по своя път и заедно с любимия човек до мен да изградим наш дом –
    <b>с уроците, които вие ми дадохте</b>.</p>
    <p>Затова с много радост ви каним да бъдете до нас и в двата специални дни:</p>
    <div class="days">
      <div class="day">
        <div class="d-label">Граждански брак</div>
        <div class="d-val">27.02.2027</div>
        <div class="d-note">подписваме официално</div>
        <div class="when">от 13:00 ч.</div>
        <div class="where">Обредна зала „Традиция“<br>гр. София</div>
      </div>
      <div class="day b">
        <div class="d-label">Сватба</div>
        <div class="d-val">2028</div>
        <div class="d-note">точната дата ще научите първи – обещаваме!</div>
      </div>
    </div>
    <p class="closing">Не се тревожете – ще идваме на гости. Най-вече в неделя. За обяд. И с празни кутии за храна.</p>
    <div class="sign">
      {seal}
      <div class="txt"><small>С обич,</small><span class="names">Мира и Теодор</span></div>
    </div>
  </div>
</section>'''


def build(name, page, body, title):
    html = (tpl.replace('/*FONTS*/', fonts).replace('<!--DEFS-->', defs)
            .replace('{{PAGE}}', page).replace('{{BODY}}', body).replace('{{TITLE}}', title))
    open(os.path.join(here, name), 'w').write(html)


cards = [card(f) for f in FAMILIES]
build('pokani-a5.html', 'A5',
      ''.join(f'<div class="sheet">{c}</div>' for c in cards),
      'Покани за семействата Савови и Илиеви · A5')
build('pokani-a4-za-izrqzvane.html', 'A4 landscape',
      f'<div class="sheet a4">{"".join(cards)}</div>',
      'Покани за семействата Савови и Илиеви · A4 за изрязване')
