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
    <p class="intro">С обич ви каним да отпразнувате с нас деня,<br>
    в който с любов и подкрепа ще се свържем<br>и вярата си завинаги ще обвържем.</p>
    <p class="verse">Ние сме като слънце и луна, като огън и вода –<br>
    различни, но в сърцата ни една е любовта.</p>
    <p class="verse">А вие сте нашата сила и опора,<br>
    като вятър, който ни води с жажда и воля.<br>
    Вашата подкрепа ни дава крила<br>
    и като звезда озарява пътя ни със светлина.</p>
    <p class="lead-in"><b>С вас искаме да споделим тези специални дни:</b></p>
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
