"""Generate buildless academic pages. Run from any directory with Python 3."""
from pathlib import Path
from string import Template
from html import escape

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / '_academic'
PAGES = [
    ('about', '/', 'About me', '关于我'),
    ('cv', '/cv/', 'Curriculum vitae', '个人简历'),
    ('research', '/research/', 'Research', '研究'),
    ('teaching', '/teaching/', 'Teaching', '教学'),
    ('miscellany', '/miscellany/', 'Miscellany', '生活与随笔'),
    ('sitemap', '/sitemap/', 'Sitemap', '网站地图'),
]
NAV = [('CV', '简历', '/cv/'), ('Research', '研究', '/research/'), ('Teaching', '教学', '/teaching/'), ('Miscellany', '生活与随笔', '/miscellany/')]


def localized_path(path, zh):
    return '/zh' + path if zh else path


def render_page(template, slug, english_path, english_title, chinese_title, zh):
    path = localized_path(english_path, zh)
    chinese_path = localized_path(english_path, True)
    title = chinese_title if zh else english_title
    nav = ''.join(
        f'<a href="{localized_path(url, zh)}"'
        + (' aria-current="page"' if english_path == url else '')
        + f'>{chinese_label if zh else english_label}</a>'
        for english_label, chinese_label, url in NAV
    )
    other_path = english_path if zh else chinese_path
    other_lang = 'en' if zh else 'zh-CN'
    switch_label = 'Read this page in English' if zh else '查看此页面的中文版'
    nav += (f'<a class="language" href="{other_path}" lang="{other_lang}" '
            f'hreflang="{other_lang}" aria-label="{switch_label}">{"English" if zh else "中文"}</a>')
    source_name = ('zh' if slug == 'about' else f'{slug}-zh') if zh else slug
    result = template.substitute(
        lang='zh-CN' if zh else 'en', title=escape(title), path=path,
        english_path=english_path, chinese_path=chinese_path,
        site_title='陈宇梁的主页' if zh else 'Yuliang Chen’s Homepage',
        home_path=localized_path('/', zh), home_label='陈宇梁 — 主页' if zh else 'Yuliang Chen — home',
        portrait_alt='陈宇梁在活动中发言' if zh else 'Yuliang Chen speaking at an event',
        sitemap_path=localized_path('/sitemap/', zh),
        description='陈宇梁，中国科学技术大学数学本科生。研究兴趣包括扩散模型、AI4Math 和统计学习。' if zh else 'Yuliang Chen, mathematics undergraduate at USTC. Research interests in diffusion models, AI for mathematics, and statistical learning.',
        skip='跳转到正文' if zh else 'Skip to content', navigation='主导航' if zh else 'Main navigation',
        nav=nav, profile_label='个人信息' if zh else 'Profile',
        bio='数学专业本科生<br>中国科学技术大学 · 少年班学院' if zh else 'Mathematics undergraduate<br>School of the Gifted Young, USTC.',
        location='中国 · 合肥' if zh else 'Hefei, China', university='中国科学技术大学' if zh else 'University of Science and Technology of China',
        university_url='https://www.ustc.edu.cn/' if zh else 'https://en.ustc.edu.cn/',
        email_label='邮箱' if zh else 'Email',
        cv_label='英文简历（PDF）' if zh else 'CV (PDF)', sitemap='网站地图' if zh else 'Sitemap', contact='联系我' if zh else 'Contact',
        footer='数学与机器学习。' if zh else 'Mathematics &amp; machine learning.', updated='最近更新：' if zh else 'Last updated:',
        content=(SOURCE / f'{source_name}.html').read_text(encoding='utf-8').strip(),
    )
    output = ROOT / path.strip('/') / 'index.html'
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(result, encoding='utf-8', newline='\n')


def build():
    template = Template((SOURCE / 'template.html').read_text(encoding='utf-8'))
    for page in PAGES:
        for zh in (False, True):
            render_page(template, *page, zh)
    print(f'Built {len(PAGES) * 2} academic pages (English and Chinese).')


if __name__ == '__main__':
    build()
