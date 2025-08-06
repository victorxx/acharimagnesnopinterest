from playwright.sync_api import sync_playwright 
import time
import os
import requests

try:
    with sync_playwright() as p:
        browser=p.chromium.launch(headless=True)
        page=browser.new_page()
        page.goto('https://br.pinterest.com/internet6g/',timeout=50000)
        page.wait_for_load_state('networkidle',timeout=50000)
        for x in range(3):
            imagens=page.locator('img')
            contagem=imagens.count()
            page.mouse.wheel(0,100000)
            for y in range(contagem):
                imagem=imagens.nth(y).get_attribute('src')
                print(f'número de imagens achadas até o momento{y}')
                print(imagem)
            browser.close()

except:
    print('deu algo errado')
