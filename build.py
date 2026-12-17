# -*- coding: utf-8 -*-
"""Собирает автономный index.html: шрифты и фото (WebP) встраиваются как base64."""
import base64
import pathlib

root = pathlib.Path(__file__).parent
fonts = root / 'fonts'
img = root / 'img'
webp = img / 'webp'


def b64_font(name):
    return base64.b64encode((fonts / name).read_bytes()).decode()


def b64_img(name):
    src = webp / name
    if not src.exists():
        src = img / name
    mime = 'image/webp' if src.suffix.lower() == '.webp' else 'image/jpeg'
    return 'data:' + mime + ';base64,' + base64.b64encode(src.read_bytes()).decode()


html = (root / 'template.html').read_text(encoding='utf-8')

site_url_file = root / 'site_url.txt'
site_url = site_url_file.read_text(encoding='utf-8').strip() if site_url_file.exists() else 'https://html.cafe/'
html = html.replace('__SITE_URL__', site_url)

for key, name in [
    ('__CAVEAT400__', 'caveat-cyrillic-400-normal.woff2'),
    ('__CAVEAT700__', 'caveat-cyrillic-700-normal.woff2'),
    ('__NEUCHA__', 'neucha-cyrillic-400-normal.woff2'),
    ('__NEUCHA_LATIN__', 'neucha-latin-400-normal.woff2'),
    ('__MARCK__', 'marck-script-cyrillic-400-normal.woff2'),
]:
    src = fonts / name
    if src.exists():
        html = html.replace(key, b64_font(name))
    else:
        print('нет шрифта:', name)

for key, name in [
    ('__IMG_LOGO__', 'logo.webp'),
    ('__IMG_HERO__', 'hero.webp'),
    ('__IMG_G1__', 'g1.webp'),
    ('__IMG_G2__', 'g2.webp'),
    ('__IMG_G3__', 'g3.webp'),
    ('__IMG_G5__', 'g5.webp'),
    ('__IMG_G7__', 'g7.webp'),
    ('__IMG_MAPFB__', 'map-fallback.webp'),
    ('__IMG_MENU_SUPY__', 'menu-supy.jpg'),
    ('__IMG_MENU_MANGAL__', 'menu-mangal.jpg'),
    ('__IMG_MENU_PREORDER__', 'menu-preorder.jpg'),
    ('__IMG_HIT_NUBAR__', 'hit-nubar.webp'),
    ('__IMG_HIT_UHA__', 'hit-uha.webp'),
    ('__IMG_HIT_SHASHLYK__', 'hit-shashlyk.webp'),
    ('__IMG_DISH_YUBILEYNIT__', 'dish-thumb-yubileyniy.webp'),
    ('__IMG_DISH_TESHCHIN__', 'dish-thumb-teshchin.webp'),
    ('__IMG_DISH_BAKLAZHAN__', 'dish-thumb-baklazhan.webp'),
    ('__IMG_DISH_NUBAR__', 'dish-thumb-nubar.webp'),
    ('__IMG_DISH_INDJI__', 'dish-thumb-indji.webp'),
    ('__IMG_DISH_UHA__', 'dish-thumb-uha.webp'),
    ('__IMG_DISH_GRIBNOY__', 'dish-thumb-gribnoy.webp'),
    ('__IMG_DISH_MERDZHIMEK__', 'dish-thumb-merdzhimek.webp'),
    ('__IMG_DISH_HARCHO__', 'dish-thumb-harcho.webp'),
    ('__IMG_DISH_SOLYANKA__', 'dish-thumb-solyanka.webp'),
    ('__IMG_DISH_BORSHCH__', 'dish-thumb-borshch.webp'),
    ('__IMG_DISH_KURINY__', 'dish-thumb-kuriny.webp'),
    ('__IMG_DISH_ASSORTI__', 'dish-thumb-assorti.webp'),
    ('__IMG_DISH_SHASHLYK_BARANINA__', 'dish-thumb-shashlyk-baranina.webp'),
    ('__IMG_DISH_SHASHLYK_GOVYADINA__', 'dish-thumb-shashlyk-govyadina.webp'),
    ('__IMG_DISH_SHASHLYK_SVININA__', 'dish-thumb-shashlyk-svinina.webp'),
    ('__IMG_DISH_SHASHLYK_PEREPEL__', 'dish-thumb-shashlyk-perepel.webp'),
    ('__IMG_DISH_LYULYA_KURICA__', 'dish-thumb-lyulya-kurica.webp'),
    ('__IMG_DISH_LYULYA_BARANINA__', 'dish-thumb-lyulya-baranina.webp'),
    ('__IMG_DISH_PECHEN__', 'dish-thumb-pechen.webp'),
    ('__IMG_DISH_FOREL_STEAK__', 'dish-thumb-forel-steak.webp'),
    ('__IMG_DISH_DORADO__', 'dish-thumb-dorado.webp'),
    ('__IMG_DISH_SEMGA__', 'dish-thumb-semga.webp'),
    ('__IMG_DISH_FOREL_OVOSHCHI__', 'dish-thumb-forel-ovoshchi.webp'),
    ('__IMG_DISH_TRESKA__', 'dish-thumb-treska.webp'),
    ('__IMG_DISH_NAR_GOVURMA__', 'dish-thumb-nar-govurma.webp'),
    ('__IMG_DISH_PIRAMIDA__', 'dish-thumb-piramida.webp'),
    ('__IMG_DISH_MEDALYON__', 'dish-thumb-medalyon.webp'),
    ('__IMG_DISH_LAGUNA__', 'dish-thumb-laguna.webp'),
    ('__IMG_DISH_SHAH_PLOV__', 'dish-thumb-shah-plov.webp'),
    ('__IMG_DISH_MIDII_SYR__', 'dish-thumb-midii-syr.webp'),
    ('__IMG_DISH_MIDII_SOUS__', 'dish-thumb-midii-sous.webp'),
]:
    src = webp / name
    if not src.exists():
        src = img / name
    if src.exists():
        if key in html:
            html = html.replace(key, b64_img(name))
    else:
        print('нет картинки:', name)

out = root / 'index.html'
out.write_text(html, encoding='utf-8')
print('ok', out.name, len(html), 'байт')

left = [k for k in ('__IMG_', '__CAVEAT', '__NEUCHA', '__MARCK') if k in html]
if left:
    print('ВНИМАНИЕ, не подставлены плейсхолдеры:', left)

admin_src = root / 'admin-template.html'
if admin_src.exists():
    ahtml = admin_src.read_text(encoding='utf-8')
    ahtml = ahtml.replace('__SITE_URL__', site_url)
    for key, name in [
        ('__CAVEAT400__', 'caveat-cyrillic-400-normal.woff2'),
        ('__CAVEAT700__', 'caveat-cyrillic-700-normal.woff2'),
        ('__NEUCHA__', 'neucha-cyrillic-400-normal.woff2'),
        ('__NEUCHA_LATIN__', 'neucha-latin-400-normal.woff2'),
        ('__MARCK__', 'marck-script-cyrillic-400-normal.woff2'),
    ]:
        src = fonts / name
        if src.exists():
            ahtml = ahtml.replace(key, b64_font(name))
        else:
            print('нет шрифта:', name)
    src = webp / 'logo.webp'
    if src.exists() and '__IMG_LOGO__' in ahtml:
        ahtml = ahtml.replace('__IMG_LOGO__', b64_img('logo.webp'))
    else:
        print('нет картинки: logo.webp')
    aout = root / 'admin.html'
    aout.write_text(ahtml, encoding='utf-8')
    print('ok', aout.name, len(ahtml), 'байт')
    aleft = [k for k in ('__IMG_', '__CAVEAT', '__NEUCHA', '__MARCK', '__SITE_URL__') if k in ahtml]
    if aleft:
        print('ВНИМАНИЕ, в админке не подставлены плейсхолдеры:', aleft)

