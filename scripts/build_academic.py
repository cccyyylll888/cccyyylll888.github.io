"""Generate buildless academic pages. Run from any directory with Python 3."""
from pathlib import Path
from string import Template
from html import escape

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / '_academic'
PAGES = [
    ('about', '/', {'en': 'About me', 'zh': '关于我', 'fr': 'À propos'}),
    ('cv', '/cv/', {'en': 'Curriculum vitae', 'zh': '个人简历', 'fr': 'Curriculum vitæ'}),
    ('research', '/research/', {'en': 'Research', 'zh': '研究', 'fr': 'Recherche'}),
    ('teaching', '/teaching/', {'en': 'Teaching', 'zh': '教学', 'fr': 'Enseignement'}),
    ('miscellany', '/miscellany/', {'en': 'Miscellany', 'zh': '生活与随笔', 'fr': 'Divers'}),
    ('sitemap', '/sitemap/', {'en': 'Sitemap', 'zh': '网站地图', 'fr': 'Plan du site'}),
]
LANGUAGES = {'en': ('en', 'English'), 'zh': ('zh-CN', '中文'), 'fr': ('fr', 'Français')}
UI = {
    'en': {
        'site_title': 'Yuliang Chen’s Homepage', 'home_label': 'Yuliang Chen — home',
        'portrait_alt': 'Yuliang Chen speaking at an event',
        'description': 'Yuliang Chen, mathematics undergraduate at USTC. Research interests in diffusion models, AI for mathematics, and statistical learning.',
        'skip': 'Skip to content', 'navigation': 'Main navigation', 'profile_label': 'Profile',
        'bio': 'Mathematics undergraduate<br>School of the Gifted Young, USTC.',
        'location': 'Hefei, China', 'university': 'University of Science and Technology of China',
        'university_url': 'https://en.ustc.edu.cn/', 'email_label': 'Email', 'cv_label': 'CV (PDF)',
        'sitemap': 'Sitemap', 'contact': 'Contact', 'footer': 'Mathematics &amp; machine learning.',
        'updated': 'Last updated:', 'language_label': 'Language', 'theme_label': 'Appearance',
        'theme_auto': 'System', 'theme_light': 'Light', 'theme_dark': 'Dark',
    },
    'zh': {
        'site_title': '陈宇梁的主页', 'home_label': '陈宇梁 — 主页',
        'portrait_alt': '陈宇梁在活动中发言',
        'description': '陈宇梁，中国科学技术大学数学本科生。研究兴趣包括扩散模型、AI4Math 和统计学习。',
        'skip': '跳转到正文', 'navigation': '主导航', 'profile_label': '个人信息',
        'bio': '数学专业本科生<br>中国科学技术大学 · 少年班学院',
        'location': '中国 · 合肥', 'university': '中国科学技术大学',
        'university_url': 'https://www.ustc.edu.cn/', 'email_label': '邮箱', 'cv_label': '英文简历（PDF）',
        'sitemap': '网站地图', 'contact': '联系我', 'footer': '数学与机器学习。',
        'updated': '最近更新：', 'language_label': '语言', 'theme_label': '外观',
        'theme_auto': '跟随系统', 'theme_light': '浅色', 'theme_dark': '深色',
    },
    'fr': {
        'site_title': 'Page de Yuliang Chen', 'home_label': 'Yuliang Chen — accueil',
        'portrait_alt': 'Yuliang Chen prenant la parole lors d’un événement',
        'description': 'Yuliang Chen, étudiant en mathématiques à l’USTC. Modèles de diffusion, IA pour les mathématiques et apprentissage statistique.',
        'skip': 'Aller au contenu', 'navigation': 'Navigation principale', 'profile_label': 'Profil',
        'bio': 'Étudiant en mathématiques<br>School of the Gifted Young, USTC.',
        'location': 'Hefei, Chine', 'university': 'Université des sciences et technologies de Chine',
        'university_url': 'https://en.ustc.edu.cn/', 'email_label': 'E-mail', 'cv_label': 'CV en anglais (PDF)',
        'sitemap': 'Plan du site', 'contact': 'Contact', 'footer': 'Mathématiques et apprentissage automatique.',
        'updated': 'Dernière mise à jour :', 'language_label': 'Langue', 'theme_label': 'Apparence',
        'theme_auto': 'Système', 'theme_light': 'Clair', 'theme_dark': 'Sombre',
    },
}


def localized_path(path, locale):
    return path if locale == 'en' else '/' + locale + path


def render_page(template, slug, english_path, titles, locale):
    path = localized_path(english_path, locale)
    nav = ''.join(
        f'<a href="{localized_path(url, locale)}"'
        + (' aria-current="page"' if english_path == url else '')
        + f'>{("简历" if locale == "zh" else "CV") if key == "cv" else labels[locale]}</a>'
        for key, url, labels in PAGES[1:5]
    )
    language_links = ''.join(
        f'<li><a href="{localized_path(english_path, key)}" lang="{code}" hreflang="{code}"'
        + (' aria-current="page"' if key == locale else '')
        + f'>{label}</a></li>'
        for key, (code, label) in LANGUAGES.items()
    )
    source_name = slug if locale == 'en' else ('zh' if slug == 'about' and locale == 'zh' else f'{slug}-{locale}')
    result = template.substitute(
        **UI[locale], lang=LANGUAGES[locale][0], title=escape(titles[locale]), path=path,
        english_path=english_path, chinese_path=localized_path(english_path, 'zh'), french_path=localized_path(english_path, 'fr'),
        home_path=localized_path('/', locale), sitemap_path=localized_path('/sitemap/', locale),
        nav=nav, language_links=language_links, language_short={'en': 'EN', 'zh': '中文', 'fr': 'FR'}[locale],
        content=(SOURCE / f'{source_name}.html').read_text(encoding='utf-8').strip(),
    )
    output = ROOT / path.strip('/') / 'index.html'
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(result, encoding='utf-8', newline='\n')


def build():
    template = Template((SOURCE / 'template.html').read_text(encoding='utf-8'))
    for page in PAGES:
        for locale in LANGUAGES:
            render_page(template, *page, locale)
    print(f'Built {len(PAGES) * len(LANGUAGES)} academic pages (English, Chinese, and French).')


if __name__ == '__main__':
    build()
