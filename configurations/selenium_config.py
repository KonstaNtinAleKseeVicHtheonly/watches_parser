#логер
from logger.logger_configuration import setup_logging
# импорты для undected_driver
import undetected_chromedriver as uc
# импорт для обычного селениума
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
#useragent
from fake_useragent import UserAgent
# прочие утилитиы 
import random
logger = setup_logging()

def setup_undetected_driver_with_proxy():
    logger.info("подключение к chrome_undetected_driver")
    # Опции Chrome
    options = uc.ChromeOptions()
    options.add_argument('--proxy-server=socks5://P7FQ8t:v9bpPd@168.81.236.73:8000')
    options.add_argument('--proxy-server=https://P7FQ8t:v9bpPd@168.81.236.73:8000')
    ua = UserAgent()
    # User-Agent и другие настройки
    options.add_argument(f'--user-agent={ua.random}')  # случайный UA
    options.add_argument("--start-maximized")
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_argument("--disable-dev-shm-usage")
    
    
    return uc.Chrome(options=options)

def setup_stealth_driver():
    options = Options()
    
    # ОСНОВНЫЕ АНТИ-ДЕТЕКТ МЕРЫ:
    options.add_argument('--proxy-server=socks5://P7FQ8t:v9bpPd@168.81.236.73:8000')
    options.add_argument('--proxy-server=https://P7FQ8t:v9bpPd@168.81.236.73:8000')
    # 1. Убираем признаки автоматизации
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    options.add_experimental_option('useAutomationExtension', False)
    
    # 2. Случайный User-Agent
    user_agents = [
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
        "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
        "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    ]
    options.add_argument(f"--user-agent={random.choice(user_agents)}")
    
    # 3. Язык и регион
    options.add_argument("--accept-language=en-US,en;q=0.9")
    options.add_argument("--lang=en-US")
    
    # 4. Разное окно браузера
    options.add_argument("--window-size=1920,1080")
    options.add_argument("--start-maximized")
    
    # 5. Отключаем функции которые выдают бота
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-extensions")
    
    driver = webdriver.Chrome(options=options)
    # 6. Убираем webdriver свойства
    driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
    driver.execute_script("Object.defineProperty(navigator, 'plugins', {get: () => [1, 2, 3]})")
    driver.execute_script("Object.defineProperty(navigator, 'languages', {get: () => ['en-US', 'en']})")
    
    return driver


def setup_simple_driver_with_proxy():
    logger.info("подключение к обычному selenium_google_driver")
    options = Options()
    ua = UserAgent()
    headers = {
    "accept-encoding": "gzip, deflate, br, zstd",
    "accept-language": "ru-RU,ru;q=0.9,en-US;q=0.8,en;q=0.7",
    "content-type": "application/json",
    "origin": "https://www.casio.com",
    "referer": "https://www.casio.com/intl/watches/all/",
    "sec-ch-ua": '"Chromium";v="142", "Google Chrome";v="142", "Not_A Brand";v="99"',
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": '"Windows"',
    "sec-fetch-dest": "empty",
    "sec-fetch-mode": "cors",
    "sec-fetch-site": "same-origin",
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36",
    "priority": "u=1, i"
    }

    for key, value in headers.items():
        options.add_argument(f"--header={key}: {value}")
        
    # options.add_argument(f'--user-agent={ua.random}')
    # options.add_argument("--start-maximized")
    # options.add_argument("--disable-blink-features=AutomationControlled")
    # options.add_argument("--disable-dev-shm-usage")
    # options.add_argument("--no-sandbox")
    # options.add_experimental_option('excludeSwitches', ['enable-logging'])  # убираем логи
    
    # Убираем ChromeDriverManager - используем системный chromedriver
    return webdriver.Chrome(options=options)