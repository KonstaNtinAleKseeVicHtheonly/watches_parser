# настройка логгера 
from logger.logger_configuration import setup_logging
# скрипты парсинга
# селениум
from configurations.selenium_config import setup_undetected_driver_with_proxy, setup_simple_driver_with_proxy, setup_stealth_driver
#bs4
from bs4 import BeautifulSoup
from configurations.bs4_config import headers,proxies

# класс контекстной утилиты
from context_tools.write_tools import FileWriterSync, FileWriterAsync
from context_tools.reader_tools import FileReaderSync, FileReaderAsync
import time
import random
import requests
# асинхронность
import asyncio
import aiohttp
from asyncio import Semaphore
from aiolimiter import AsyncLimiter
from aiohttp_retry import RetryClient, ExponentialRetry
#основные скритпы парсинга
from parsing_scripts.sync_parsing_tools import extract_and_load_all_wathces,parse_all_wathces_urls
from parsing_scripts.async_parsing_tools import load_all_wathces_html_pages_with_session


logger = setup_logging() 


api_base_url = "https://www.g-store.ru/ajax/html/catalog.list.php?filter%5Bcategory%5D%5B0%5D=casio-g-shock&page=" # страница куда отправляют запрос для получения инфы
            
gshock_store_base_url = "https://www.g-store.ru"

def main():
    '''цикл для поиска и сохранения всех ссылок на часы по api запросу и сохранению по указанному пути'''
    try:
        parse_all_wathces_urls(api_base_url,r"D:\vsc\projects\real_parsing_projects\casio_wathces_parser\info_rom_site\urls_wtaches_to_parse.txt",headers)
        return True
    except Exception as err:
        logger.critical(f"Произогла ошибка в основном методе main {err}")
        return False
            
            
async def main_2():
    '''цикл для асинхронного скачивания всех страниц моделей часов в файл по скачанным из main ссылкам и и сохраненя html
    страниц по указанному сайту'''
    try:
        path_to_get_urls = r"D:\vsc\projects\real_parsing_projects\casio_wathces_parser\info_rom_site\urls_watches_final.txt"
        await load_all_wathces_html_pages_with_session(path_to_get_urls, headers)
        logger.info("все страницы сохранены успешно")
        return True
    except Exception as err:
        logger.critical(f"что то произошло в основном цикле main_2 : {err}")
        return False

def main_3():
    '''цикл для парсинга скачанных в main_2 html страниц кода и сохранения основной
    инфы о часах(цена ссылка модель и т.д) в json файл по указанному пути'''
    try:
        path_to_get_info = r"D:\vsc\projects\real_parsing_projects\casio_wathces_parser\info_rom_site\pages_for_async_var" # папка с файлами Html страниц часов
        path_to_load_info = r"D:\vsc\projects\real_parsing_projects\casio_wathces_parser\info_rom_site\final_info\final_extracted_info.json"# итоговый json для записи
        extract_and_load_all_wathces(path_to_get_info, path_to_load_info)
        logger.info("цикл main_3 по парсингу и сохранению инфы в json завершен")
        return True
    except Exception as err:
        logger.critical(f"что то произошло в основном цикле main_3 {err}")
        return False
        


    
if __name__ == '__main__':
    logger.info("запуск main")
    print(main_3())
    logger.info("завершение main")