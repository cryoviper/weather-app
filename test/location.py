"""Run with Python and Playwright Chromium. No real location is requested."""
from pathlib import Path
import functools
import http.server
import threading
import sys
from playwright.sync_api import sync_playwright, expect

root = Path(__file__).resolve().parents[1]
handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(root))
server = http.server.ThreadingHTTPServer(('127.0.0.1', 0), handler)
threading.Thread(target=server.serve_forever, daemon=True).start()
url = sys.argv[1] if len(sys.argv)>1 else f'http://127.0.0.1:{server.server_port}/'
weather = dict(timezone='Asia/Kolkata',current=dict(uv_index=0,time='2026-12-30T11:00', temperature_2m=19, weather_code=0,
    is_day=1, apparent_temperature=18, relative_humidity_2m=50, wind_speed_10m=10),
    hourly=dict(time=[]),daily=dict(time=[],temperature_2m_min=[10],temperature_2m_max=[22],uv_index_max=[3]))
with sync_playwright() as pw:
    browser = pw.chromium.launch()
    page = browser.new_page(viewport=dict(width=360,height=800),permissions=['geolocation'],
        geolocation=dict(latitude=28.61391,longitude=77.20904))
    errors = []
    page.on('pageerror', lambda e: errors.append(str(e)))
    page.route('https://api.open-meteo.com/**', lambda r:r.fulfill(json=weather))
    calls = []
    def reverse(route):
        calls.append(route.request.url)
        if len(calls)==1:
            route.fulfill(json=dict(city='New Delhi',principalSubdivision='Delhi',countryName='India'))
        elif len(calls)==2:
            route.fulfill(json=dict(city='',locality='Village',countryName='India'))
        else:
            route.abort()
    page.route('https://api.bigdatacloud.net/**',reverse)
    page.clock.set_fixed_time('2026-12-30T05:38:00Z')
    page.goto(url)
    q = page.locator
    expect(q('#place')).to_have_text('Jaipur')
    q('#locate').click()
    expect(q('#place')).to_have_text('New Delhi')
    expect(q('#region')).to_have_text('Delhi, India')
    assert 'latitude=28.614&longitude=77.209&' in calls[0]
    expect(q('#uv')).to_contain_text('0')
    expect(q('#localTime')).to_contain_text('11:08')
    expect(q('#reading')).to_contain_text('11:00')
    page.clock.set_fixed_time('2026-12-30T05:39:00Z')
    expect(q('#localTime')).to_contain_text('11:09')
    q('#correct').click()
    expect(q('#q')).to_be_focused()
    assert page.evaluate('document.body.scrollWidth')==360
    page.reload()
    expect(q('#place')).to_have_text('New Delhi')
    assert len(calls)==1
    q('#locate').click()
    expect(q('#place')).to_have_text('Village')
    q('#locate').click()
    expect(q('#place')).to_have_text('28.61° N, 77.21° E')
    expect(q('#nowTemp')).to_have_text('19°')
    page.evaluate('void (navigator.geolocation.getCurrentPosition = (ok, fail) => fail({code:1}))')
    q('#locate').click()
    expect(q('#status')).to_contain_text('denied')
    page.evaluate('void (navigator.geolocation.getCurrentPosition = ok => window.late = ok)')
    q('#locate').click()
    q('#recent button').last.click()
    page.evaluate('window.late({coords:{latitude:22,longitude:33}})')
    expect(q('#place')).to_have_text('Jaipur')
    assert not errors, errors
    print('Location tests passed')
