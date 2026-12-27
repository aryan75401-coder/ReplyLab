from pathlib import Path
import json,os
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=os.getenv("CHROME_PATH") or None)
    for width in [390,1280]:
        page=browser.new_page(viewport=dict(width=width,height=850))
        page.goto(Path(__file__).with_name("index.html").resolve().as_uri())
        for i in range(10):
            page.select_option('#ticket',index=i)
            for variant in ['A','B']:
                page.click('#'+variant)
                assert ('Treat the ticket' in page.input_value('#question'))==(variant=='B')
                page.click('#demo')
                assert '5/5' in page.inner_text('#feedback'),(i,page.inner_text('#feedback'))
                assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
        assert page.inner_text('#stats').count('0/10')==2
        page.click('#clear')
        page.fill('#answer','bad JSON')
        page.click('#check')
        assert 'Invalid JSON' in page.inner_text('#feedback')
        page.fill('#answer',json.dumps(dict(category='other',action='inform',reply='Send your password.')))
        page.click('#check')
        assert '1/5' in page.inner_text('#feedback')
        with page.expect_download() as saved:
            page.click('#download')
        rows=json.loads(saved.value.path().read_text())
        assert len(rows)==1 and not rows[0]['passed']
        print('Passed',width)
        page.close()
