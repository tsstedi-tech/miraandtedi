"""Builds the family invitations: one A5 card per family, and an A4 sheet with both cards for cutting.

Usage: python3 build.py <fonts_inline.css> <defs.svg> <seal.svg>
"""
import sys, os

here = os.path.dirname(os.path.abspath(__file__))
fonts, defs, seal = (open(p).read() for p in sys.argv[1:4])
seal = seal.replace('class="seal"', 'class="seal"', 1)
tpl = open(os.path.join(here, 'template.html')).read()

FAMILIES = ['Савови', 'Илиеви']


CORNERS = ''.join(f'<svg class="corner {c}"><use href="#corner"/></svg>' for c in ('tl', 'tr', 'bl', 'br'))


def card(family):
    return f'''
<section class="card">
  <div class="frame"></div>{CORNERS}
  <div class="content">
    <div class="kicker">Скъпо семейство</div>
    <h1>{family}</h1>
    <svg class="divider"><use href="#div"/></svg>
    <p>Ние, <span class="names">Мирела и Теодор</span>, с много любов ви каним да споделите с нас един от най-красивите
    и вълнуващи дни в живота ни – деня, в който ще си кажем заветното „Да“ и с обич, вяра и обещание
    ще свържем пътищата си завинаги.</p>
    <p class="verse">Ние сме като слънцето и луната, като огъня и водата – различни по своята същност,
    но обединени от една голяма любов.</p>
    <p>А вие сте нашата опора, нашата сила и вдъхновение. Вие сте онези, които ни дават крила,
    озаряват пътя ни и ни напомнят, че любовта е още по-красива, когато е споделена с най-близките ни хора.</p>
    <p>Затова искаме именно с вас да споделим този незабравим миг и да превърнем деня в скъп спомен,
    който ще носим в сърцата си завинаги.</p>
    <p class="lead-in">Очакваме ви с много обич на:</p>
    <div class="event">
      <div class="e-date">27.02.2027 г. <span>|</span> 13:00 ч.</div>
      <div class="e-place">Обредна зала „Триадица“ · гр. София</div>
    </div>
    <div class="sign">
      {seal}
      <div class="txt"><small>С обич,</small><span class="names">Мирела и Теодор</span></div>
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

# One file per family, so each invitation can be downloaded on its own.
SLUGS = {'Савови': 'savovi', 'Илиеви': 'ilievi'}
for f, c in zip(FAMILIES, cards):
    build(f'pokana-{SLUGS[f]}.html', 'A5', f'<div class="sheet">{c}</div>', f'Покана за семейство {f} · A5')
