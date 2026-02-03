# настройка логгера 
from logger.logger_configuration import setup_logging
# утилиты
import time
import random
#контекстные утилиты
from context_tools.write_tools import FileWriterSync
from context_tools.reader_tools import FileReaderSync
# парсинг
import requests
from bs4 import BeautifulSoup
# класс касмтоного менеджера with
# доп утилиты
from utils.os_utils import _extract_folder_files_path


logger = setup_logging() 

def parse_current_api_url(url:str,path_to_load_urls:str,headers):
    '''по данной api ссылке берет все ссылки на часы, делает абсолютыне ссыкли и записывает их в файл'''
    try:
        response = requests.get(url,headers=headers,timeout=4)
        if response.ok:
            soup = BeautifulSoup(response.text, 'lxml')
            relative_urls = [elem.find('a',class_='item__photo').get('href') for elem in soup.select('div[class="grid__cell"]') if elem.find('a',class_='item__photo')]# получение отсносительны ссылок на часы с сайта
            final_urls = _make_absolute_urls(relative_urls) # создание асболютных ссылок из относительных
            FileWriterSync.write_info_html(path_to_load_urls, '\n'.join(final_urls),'a')
            logger.info(f"ссылки на часы по api {url} записаны по пути")
            return True
        logger.warning(f"Ошибка при подключении {response.status_code}")
        return False
    except Exception as err:
        raise ValueError(f"произошла ошибка {err} при парсинге api ссылки{url}")
    
def _make_absolute_urls(urls_lst:list[str])->list[str]:
    """из списка относительных ссылок по заданному основанию вернет список асболютных ссылок. Пока что встроенно внутрь функции основание для ссылок"""
    return ["https://www.g-store.ru" + url for url in urls_lst]
    
def parse_all_wathces_urls(base_url:str,path_to_load_info,headers):
    '''циклом проходится и формирует все api ссылки по которым можно отрпавить api запрос для получения инфы о часах
    (цикл задаю вручную эмпирически выясняя крайнюю страницу)
    base_url - ссылка для формирование текущего api запроса т.к там отличается параметр step в самой ссылке,
    path_to_load_info - файл (в текстовом формате), куда надо записать инфу со всего сайта.
    '''
    for step in range(1,64):
        try:
            current_api_url = base_url + str(step)
            parse_current_api_url(current_api_url, path_to_load_info,headers)
            time.sleep(random.randint(1,2))
        except Exception as err:
            logger.warning(f"Ошибка при парсинге api_url: {err}, продолжае работу")
            continue
    logger.info(f"все ссылки успещно сохранены в файл {path_to_load_info}")
    return True


def extract_info_from_wathces_page(watches_page:str)->dict[str:str]:
    '''по файлу с html полотном текущих часов извлекает необходимую инфу: модель, стоимость, описание и ссылка на данную модель
    и возвращает в виде словаря'''
    try:
        soup = BeautifulSoup(watches_page,'lxml')
        current_info_dict = {}
        current_info_dict['model_name'] = soup.find('div', class_='product__name').find('h1').text.strip() if soup.find('div', class_='product__name') else 'no_info'
        logger.info(f"начинаем извлечение инфы из текущей модели часов : {current_info_dict['model_name']}")
        if soup.find('div', class_='product__wishlist-note'):# значит товара нет в наличии
            current_info_dict['price'] = 'не определена'
            current_info_dict['available'] = 'нет в наличии'
        else:
            current_info_dict['price'] = soup.find('div', class_='product__offer-price').text if soup.find('div', class_='product__offer-price') else 'no_info'
            current_info_dict['available'] = soup.find('div', class_='product__stock-title').text if soup.find('div', class_='product__stock-title') else 'no_info'
        current_info_dict['url'] = soup.find('link', rel='canonical').get('href') if soup.find('link', rel='canonical') else 'no_info'
        current_info_dict['description'] = soup.find('div', class_='content').text.strip() if soup.find('div', class_='content') else 'no_info'
        tags_div = soup.find('div', class_='tags')
        current_info_dict['functionality'] =[elem.text.strip() for elem in tags_div if elem and elem.get_text(strip=True)] if tags_div else ['no_info']
        logger.info(f"инфа о модели {current_info_dict['url']} успешно спаршена")
        return current_info_dict
    except Exception as err:
        logger.warning(f"Произошла ошибка при парсинге модели {current_info_dict['model_name']} : {err}")


def extract_and_load_all_wathces(path_to_get_pages:str,path_to_load_info):
    '''по пути указанному в path_to_get_pages берет все файлы и итерируясь по ним прасит всю необходимую инфу
    и сохраняет в папку по пути path_to_load_info'''
    try:
        all_html_pages = _extract_folder_files_path(path_to_get_pages)
        for current_page in all_html_pages:
            page_info = FileReaderSync.text_reader(current_page)
            extracted_page_info:dict[str:str] = extract_info_from_wathces_page(page_info)
            FileWriterSync.write_info_json(path_to_load_info,'a',extracted_page_info)
            logger.info(f"текущая страница по пути {current_page} успешно записана")
        logger.info("Инфа со всех страниц успешно спрашена")
        return True
    except Exception as err:
        logger.warning(f"что то случилось при извлечении инфы из html страниц часов : {err}")
        
        
