"""Generate buildless academic pages. Run from any directory with Python 3."""
from pathlib import Path
from string import Template
from html import escape

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / '_academic'
PAGES = [
    ('about', '/', 'About me'),
    ('cv', '/cv/', 'Curriculum vitae'),
    ('research', '/research/', 'Research'),
    ('teaching', '/teaching/', 'Teaching'),
    ('miscellany', '/miscellany/', 'Miscellany'),
    ('zh', '/zh/', '关于我'),
    ('sitemap', '/sitemap/', 'Sitemap'),
]
NAV = [('CV', '/cv/'), ('Research', '/research/'), ('Teaching', '/teaching/'), ('Miscellany', '/miscellany/')]


def build():
    template = Template((SOURCE / 'template.html').read_text(encoding='utf-8'))
    for slug, path, title in PAGES:
        zh = slug == 'zh'
        nav = ''.join(f'<a href="{url}"' + (' aria-current="page"' if path == url else '') + f'>{label}</a>' for label, url in NAV)
        nav += '<a class="language" href="/" lang="en">English</a>' if zh else '<a class="language" href="/zh/" lang="zh-CN">中文</a>'
        result = template.substitute(
            lang='zh-CN' if zh else 'en', title=escape(title), path=path,
            description='陈宇梁，中国科学技术大学数学本科生。研究兴趣包括扩散模型、AI4Math 和统计学习。' if zh else 'Yuliang Chen, mathematics undergraduate at USTC. Research interests in diffusion models, AI for mathematics, and statistical learning.',
            skip='跳转到正文' if zh else 'Skip to content', navigation='主导航' if zh else 'Main navigation',
            nav=nav, profile_label='个人信息' if zh else 'Profile',
            bio='数学专业本科生<br>中国科学技术大学 · 少年班学院' if zh else 'Mathematics undergraduate<br>School of the Gifted Young, USTC.',
            location='中国 · 合肥' if zh else 'Hefei, China', university='中国科学技术大学' if zh else 'University of Science and Technology of China',
            cv_label='简历（PDF）' if zh else 'CV (PDF)', sitemap='网站地图' if zh else 'Sitemap', contact='联系我' if zh else 'Contact',
            footer='数学与机器学习。' if zh else 'Mathematics &amp; machine learning.', updated='最近更新：' if zh else 'Last updated:',
            content=(SOURCE / f'{slug}.html').read_text(encoding='utf-8').strip(),
        )
        output = ROOT / path.strip('/') / 'index.html'
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(result, encoding='utf-8', newline='\n')
    print(f'Built {len(PAGES)} academic pages.')


if __name__ == '__main__':
    build()
