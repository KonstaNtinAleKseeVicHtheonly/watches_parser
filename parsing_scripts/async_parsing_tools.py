# настройка логгера 
from logger.logger_configuration import setup_logging
# асинхронность
import asyncio
import aiohttp
from asyncio import Semaphore
from aiolimiter import AsyncLimiter
from aiohttp_retry import RetryClient, ExponentialRetry
# 
# класс контекстной утилиты
from context_tools.write_tools import FileWriterSync, FileWriterAsync
from context_tools.reader_tools import FileReaderSync, FileReaderAsync
#
import random
#


logger = setup_logging()


async def load_current_watches_html_task(url:str,semaphore,limiter,headers):
    '''Таска которая по по данной ссылке сохраняет инфу с html страницей часов имя определяется по названию'''
    async with semaphore:
        async with limiter:
            try:
                async with aiohttp.request('GET', url,headers=headers) as response:
                    if response.status == 200:
                        await asyncio.sleep(random.randint(1,2))
                        logger.info(f"подключение по ссылке {url}, произведено успешно")
                        current_data = await response.text()
                        current_path = rf"D:\vsc\projects\real_parsing_projects\casio_wathces_parser\info_rom_site\wathces_html_pages\{url.split('/')[-2]}.txt"
                        await FileWriterAsync.async_write_info_html(current_path,'a',current_data)
                    else:
                        logger.warning(f"ошибка при подключении по ссылке {url} : {response.status}")             
            except asyncio.TimeoutError:
                logger.warning(f"Таймаут по ссылке {url}")
            except aiohttp.ClientError as e:
                logger.warning(f"Ошибка соединения для offset {url}: {e}")
            except Exception as e:
                logger.warning(f"Неожиданная ошибка для offset {url}: {e}")
                                
async def load_all_wathces_html_pages(path_to_get_urls:str,headers):
    '''По указанному пути до файла берет все ссылки  и сохраняет инфу о них в заданноую папку'''
    # ограничения по одновременным подключениям
    semaphore = Semaphore(5)  # Макс. 3 параллельных
    limiter = AsyncLimiter(7, 1)      # Макс. 2 запроса в секунду
    tasks = []
    try:
        for current_url in FileReaderSync.text_reader(path_to_get_urls).split():
            logger.warning(f"текущая ссылка {current_url}")
            tasks.append(load_current_watches_html_task(current_url,semaphore,limiter,headers))
        logger.info("таски успешно собраны запускаю цикл")
        await asyncio.gather(*tasks)
    except Exception as err:
        logger.warning(f"что то в асинхронном цикле с тасками {err}")
        
        
# аналогичный вариант но через сессию и настроенные ретраи пре неуддачном подключении
async def load_current_watches_html_task_with_session(url:str,client_session,semaphore,limiter):
    '''по данной ссылке сохраняет инфу с html страницей часов'''
    async with semaphore:
        async with limiter:
            try:
                async with client_session.get(url) as response:
                    if response.status == 200:
                        await asyncio.sleep(random.randint(1,2))
                        logger.info(f"подключение по ссылке {url}, произведено успешно")
                        current_data = await response.text()
                        # хардкод пути сохранения ибо какой то треш просиходит при передаче инфы
                        current_path = rf"D:\vsc\projects\real_parsing_projects\casio_wathces_parser\info_rom_site\pages_for_async_var\{url.split('/')[-2]}.txt"
                        
                        await FileWriterAsync.async_write_info_html(current_path,'a',current_data)
                    else:
                        logger.warning(f"ошибка при подключении по ссылке {url} : {response.status}")             
            except asyncio.TimeoutError:
                logger.warning(f"Таймаут по ссылке {url}")
            except aiohttp.ClientError as e:
                logger.warning(f"Ошибка соединения для offset {url}: {e}")
            except Exception as e:
                logger.warning(f"Неожиданная ошибка для offset {url}: {e}")


async def load_all_wathces_html_pages_with_session(path_to_get_urls:str,headers):
    '''По указанному пути до файла берет все ссылки  и через таски сохраняет инфу о них в заданноую папку
    также настроено количество максимальныйх и одновременных подключений, задана сессия'''
    semaphore = Semaphore(5)  # Макс. 5 параллельных
    limiter = AsyncLimiter(5, 1)      # Макс. 5 запроса в секунду
    # ограничения по одновременным подключениям
    async with aiohttp.ClientSession(headers=headers) as session:
        retry_options = ExponentialRetry(attempts=4, statuses={404,503},max_timeout=10)# настроили 4 попытки переподкючения при возникновении кода 503 и 404
        async with RetryClient(raise_for_status=False,retry_options=retry_options,client_session=session) as retry_client:
                tasks = []
                try:
                    for current_url in FileReaderSync.text_reader(path_to_get_urls).split():
                        logger.warning(f"текущая ссылка {current_url}")
                        tasks.append(load_current_watches_html_task_with_session(current_url,retry_client,semaphore,limiter))
                    logger.info("таски успешно собраны запускаю цикл")
                    await asyncio.gather(*tasks)
                except Exception as err:
                    logger.warning(f"что то в асинхронном цикле с тасками {err}")
                    
                    
