#!/usr/bin/env python3
"""Verify policy disclosures and generated pages for every Mossoming locale."""
import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
LOCALES = ('en', 'es', 'pt-BR', 'fr', 'de', 'ko', 'ja', 'zh-Hans', 'zh-Hant')
PAGES = {'landing': '', 'support': 'support', 'terms': 'terms', 'privacy': 'privacy', 'safety': 'child-safety'}
# Visible writing date, screen error counts, on-device reply history.
DISCLOSURES = {
    'en': ('the date you wrote it', 'screen error', 'recently opened replies'),
    'de': ('das Datum, an dem du ihn geschrieben hast', 'Bildschirmfehler', 'geöffneter Antworten'),
    'es': ('la fecha en que la escribiste', 'errores de pantalla', 'respuestas que abriste'),
    'fr': ('la date à laquelle vous l’avez écrite', 'erreurs d’écran', 'réponses ouvertes'),
    'pt-BR': ('a data em que você a escreveu', 'erros de tela', 'respostas abertas'),
    'ko': ('쓴 날짜', '화면 오류', '최근에 연 답장'),
    'ja': ('書いた日付', '画面のエラー', '最近開いた返信'),
    'zh-Hans': ('写信日期', '页面错误', '最近打开的回信'),
    'zh-Hant': ('寫信日期', '頁面錯誤', '最近開啟的回信'),
}
STALE = re.compile(
    r'\bno (?:third-party )?ads\b|\bad.free\b|without (?:analytics or )?advertising SDKs|'
    r'\bsin anuncios\b|\bsem anúncios\b|\bsans publicité\b|ohne Werbung|keine Werbung|'
    r'광고가 없|광고도, 유료|제3자 광고나|広告(?:なしです|はありません|も有料機能も)|'
    r'(?:没有广告|無廣告|无广告|沒有廣告)|(?:不使用分析或广告 SDK|不使用分析或廣告 SDK)',
    re.IGNORECASE,
)
# Each of these means a global ad-free claim only in the landing text.
# Letter features stay usable with rewarded ads off; that is not a global ad-free claim.
STALE_GLOBAL = re.compile(
    r'\bwith no ads\b|no third-party ads|no (?:analytics or )?advertising SDKs|'
    r'gratis,? (?:y )?sin anuncios|grátis,? (?:e )?sem anúncios|gratuit,? sans publicité|'
    r'kostenlos(?: und|,)? ohne Werbung|keine Werbung Dritter|'
    r'광고가 없|광고도, 유료|제3자 광고나|広告(?:なしです|はありません|も有料機能も)|'
    r'(?:没有广告|無廣告|无广告|沒有廣告)|(?:不使用分析或广告 SDK|不使用分析或廣告 SDK)',
    re.IGNORECASE,
)


# The rewarded-ad models earlier editions replaced: an 18-or-younger / 19-or-older age
# group with a personalized-ads switch, and later "no ATT prompt, non-personalized (G) for
# everyone". Ads are now optional for everyone aged 14 and over: iOS asks for ATT once after
# onboarding (allowed: personalized, rated up to G); denied or undetermined, and always on
# Android: non-personalized, rated up to teen (T).
STALE_AD_MODEL = re.compile(
    r'age group|personalized ads switch|personalized ads are off by default|tracking permission and regional consent|'
    r'연령대|맞춤 광고 스위치|맞춤 광고가 기본적으로 꺼져|추적 권한과 지역별 동의',
    re.IGNORECASE,
)
AGE_GROUP = re.compile(r'(?<!\d)1[89](?!\d)')
G_RATING = re.compile(r'[(（]G[)）]')
T_RATING = re.compile(r'[(（]T[)）]')
# The "we never ask for ATT / permission to track" claims, now false: iOS asks once after onboarding.
STALE_NO_ATT = re.compile(
    r'we do not ask for App Tracking Transparency|we do not request permission to track|'
    r'ATT\) 권한을 요청하지 않습니다|추적할 권한은 요청하지 않습니다|'
    r'no pedimos el permiso de transparencia|no pedimos permiso para rastrearte|'
    r'não pedimos a permissão da Transparência|não pedimos permissão para rastrear|'
    r'ne demandons pas l’autorisation de transparence|ne demandons pas l’autorisation de vous suivre|'
    r'bitten wir nicht über App-Tracking-Transparenz|wir bitten nicht um die Erlaubnis|'
    r'ATT）の許可を求めません|追跡の許可は求めません|'
    r'不会通过 App 跟踪透明度|我们不会请求跨应用跟踪权限|'
    r'不會透過 App 追蹤透明度|我們不會要求跨 App 追蹤權限',
    re.IGNORECASE,
)
# Localized "we do not request ads" for when Google's consent tool does not permit requests.
NO_ADS = {
    'en': 'do not request ads',
    'es': 'no solicitamos anuncios',
    'pt-BR': 'não solicitamos anúncios',
    'fr': 'ne demandons aucune publicité',
    'de': 'fordern wir keine Anzeigen an',
    'ko': '광고를 요청하지 않습니다',
    'ja': '広告をリクエストしません',
    'zh-Hans': '不会请求广告',
    'zh-Hant': '不會要求廣告',
}


def shape(value):
    if isinstance(value, dict):
        return {key: shape(field) for key, field in value.items()}
    if isinstance(value, list):
        return [shape(item) for item in value]
    return type(value).__name__


def load(locale):
    return json.loads((Path(__file__).parent / 'i18n' / f'{locale}.json').read_text())


def check(locales=LOCALES):
    expected_shape = shape(load('en'))
    for locale in locales:
        doc = load(locale)
        assert not STALE_NO_ATT.search(json.dumps(doc, ensure_ascii=False)), (locale, 'stale "we do not ask for ATT" claim')
        assert shape(doc) == expected_shape, (locale, 'localized structure differs from en.json')
        landing = doc['landing']
        for text in (landing['description'], *landing['facts']):
            assert not STALE.search(text), (locale, text)
        privacy, terms, support = (doc[key] for key in ('privacy', 'terms', 'support'))
        sections = privacy['sections']
        date, error, history = DISCLOSURES[locale]
        for line in (landing['facts'][1], privacy['summary'][0], sections[0]['p'][2]):
            assert date in line, (locale, 'missing writing date', line)
        details = next((line for line in sections[0]['p'] if error.casefold() in line.casefold()), '')
        purpose = next((line for line in sections[2]['p'] if error.casefold() in line.casefold()), '')
        retention = next((line for line in sections[5]['p'] if error.casefold() in line.casefold()), '')
        assert 'IP' in details and purpose and '90' in retention, (locale, 'missing screen error disclosure')
        assert history in sections[0]['p'][-1], (locale, 'missing reply history')
        reward = terms['sections'][6]['p'][0]
        assert re.findall(r'(\d+)\s*%', reward) == ['2', '20', '50', '20', '8'], locale
        for text in (reward, privacy['summary'][3], support['faq'][-1]['a'], sections[0]['p'][-2]):
            assert not AGE_GROUP.search(text), (locale, 'age group', text)
            assert not STALE_GLOBAL.search(text), (locale, text)
        assert re.search(r'(?<!\d)14(?!\d)', sections[7]['p'][-1]), locale
        assert re.search(r'(?<!\d)27(?!\d)', terms['date']), locale
        assert 'OpenAI' in sections[3]['p'][0], locale
        providers = sections[4]['list']
        assert all(marker in providers[2] for marker in ('APNs', 'FCM')), locale
        assert all(marker in providers[3] for marker in ('Google AdMob', 'UMP', 'https://policies.google.com/privacy', 'IP', 'SDK')), locale
        platform = sections[4]['after'][0]
        assert all(marker in platform for marker in ('iOS', 'ATT', 'Android', 'AdServices')), locale
        assert len(sections[4]['after']) == 2, locale
        assert len(sections[2]['p']) == 3 and len(sections[5]['p']) == 7 and len(sections[6]['p']) == 3, locale
        for text in (reward, support['faq'][-1]['a'], privacy['summary'][3], platform):
            assert G_RATING.search(text), (locale, 'general-audience (G) ads', text)
            assert T_RATING.search(text), (locale, 'teen (T) ads', text)
        assert NO_ADS[locale] in platform, locale
        child_safety = (Path(__file__).parent / 'docs' / locale / 'child-safety.md').read_text()
        visibility = next((line.rsplit('**', 1)[-1] for line in child_safety.splitlines() if line.startswith('- ') and date in line), '')
        assert re.search(r'(?<!\d)30(?!\d)', privacy['date']) and '2026' in privacy['date'], locale
        assert privacy['date'] in child_safety.splitlines()[2], (locale, 'child safety effective date')
        assert date in visibility, (locale, 'missing child safety writing date')
        assert not STALE_NO_ATT.search(child_safety) and G_RATING.search(child_safety) and T_RATING.search(child_safety), (locale, 'child-safety ad claim')
        base = ROOT / 'moss' / ('' if locale == 'en' else locale.lower())
        evidence = {
            'landing': [landing['description'], landing['facts'][1], landing['facts'][2]],
            'safety': [privacy['date'], visibility],
            'support': [support['faq'][-1]['a']],
            'terms': [terms['date'], reward],
            'privacy': [privacy['date'], privacy['summary'][0], sections[0]['p'][2], details, purpose, retention, sections[0]['p'][-1],
                        privacy['summary'][3], sections[0]['p'][-2], sections[2]['p'][-1], sections[3]['p'][0],
                        providers[2], providers[3], platform, sections[2]['p'][0], sections[5]['p'][-1],
                        sections[6]['p'][1], sections[7]['p'][-1]],
        }
        for page, fragments in evidence.items():
            output = (base / PAGES[page] / 'index.html').read_text()
            assert f'<html lang="{locale}">' in output, (locale, page)
            assert not STALE_GLOBAL.search(output), (locale, page, 'stale ad-free claim')
            assert not STALE_AD_MODEL.search(output), (locale, page, 'stale age-group or personalized-ad claim')
            assert not STALE_NO_ATT.search(output), (locale, page, 'stale "we do not ask for ATT" claim')
            assert not AGE_GROUP.search(re.sub(r'<[^>]+>', ' ', output)), (locale, page, 'stale 18/19 age group')
            for fragment in fragments:
                assert fragment in output or html.escape(fragment, quote=True) in output, (locale, page, fragment)
            assert ('name="apple-itunes-app"' in output) == (page == 'landing'), (locale, page, 'app banner on landing only')
            images = re.findall(r'https://littlegd\.github\.io(/moss/assets/og/[\w-]+\.jpg)', output)
            if page == 'landing':
                images += re.findall(r'src="(/moss/assets/shots/[\w-]+/\d+\.webp)"', output)
            assert images and all((ROOT / i.lstrip('/')).is_file() for i in images), (locale, page, 'missing preview or screenshot file')
    assert len(list((ROOT / 'moss').glob('**/index.html'))) == 54
    print(f'PASS ({", ".join(locales)}): writing dates, screen errors, reply history, locale structure, effective date, rewards 2/20/50/20/8%, '
          'no age group, optional ads (iOS ATT allowed: personalized (G); otherwise and Android: non-personalized up to (T)), '
          'no stale no-ATT claims, AdMob and APNs/FCM coverage, no stale ad claims.')


if __name__ == '__main__':
    wanted = tuple(sys.argv[1:]) or LOCALES
    assert set(wanted) <= set(LOCALES), f'unknown locale; choose from {LOCALES}'
    check(wanted)
