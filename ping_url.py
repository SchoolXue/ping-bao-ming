import time
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager

URL = "https://bao-ming.com/eb/content/7032"
INTERVAL = 3  # 每 3 秒檢查一次

def ping():
    print(f"準備啟動隱藏式瀏覽器 (Headless Chrome) 來避開防火牆...")
    
    options = webdriver.ChromeOptions()
    options.add_argument('--headless') # 不顯示瀏覽器視窗
    options.add_argument('--disable-blink-features=AutomationControlled')
    options.add_argument('--disable-infobars')
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-dev-shm-usage')
    # 防止載入圖片以加快速度
    prefs = {"profile.managed_default_content_settings.images": 2}
    options.add_experimental_option("prefs", prefs)

    # 啟動 ChromeDriver
    service = ChromeService(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)
    
    # 反偵測機制
    driver.execute_cdp_cmd("Page.addScriptToEvaluateOnNewDocument", {
        "source": "Object.defineProperty(navigator, 'webdriver', {get: () => undefined})"
    })

    print(f"開始持續監控網頁: {URL}")
    print(f"檢查間隔: {INTERVAL} 秒")
    print("按下 Ctrl+C 可以停止執行。\n")

    try:
        while True:
            try:
                driver.get(URL)
                now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                
                # 取得網頁原始碼長度
                html = driver.page_source
                
                if html and len(html) > 100:
                    print(f"[{now}] 狀態: 成功載入 | 網頁大小: {len(html):,} bytes")
                else:
                    print(f"[{now}] 狀態: 發生異常 | 網頁可能被阻擋")
                    
            except Exception as e:
                now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                print(f"[{now}] 連線或載入錯誤: {e}")
            
            time.sleep(INTERVAL)
            
    except KeyboardInterrupt:
        print("\n已停止監控網頁。")
    finally:
        driver.quit()

if __name__ == "__main__":
    ping()
