from logger.logger_configuration import setup_logging
import json
import csv
import aiofiles
import os
from img2pdf import convert 
logger = setup_logging()


# синхронные скрипты


class FileWriterSync:
    '''Класс с Синхроными! методами для записи инфы в разных вариантах:json, csv,html, binary'''
    @classmethod
    def write_image(cls,path:str,mode,image_data:bytes):
        try:
            with open(path, mode=mode) as file:
                file.write(image_data)
            logger.info(f"Фотка  успешно записана по пути{path}")
            return True
        except Exception as err:
            logger.warning(f"при записи инфы на {path}, произошла ошибка {err}")
            return False
    @classmethod
    def write_info_html(cls,path:str,mode,content:str):
        '''записывает инфу с спаршенной странице по указанному адресу в html формате'''
        try:
            with open(path, mode=mode, encoding='utf-8') as file:
                file.write(content)
            logger.info(f"инфа успешно записана по пути{path}")
            return True
        except Exception as err:
            logger.warning(f"при записи инфы на {path}, произошла ошибка {err}")
            return False
    @classmethod 
    def write_info_json(cls,path:str,mode:str,content:dict):
        '''записывает инфу с спаршенной странице по указанному адресу в html формате
        Адаптирована работа под режиы a,w,r'''
        try:
            if mode == 'a':  # режим добавления
                if os.path.exists(path):
                    try:
                        with open(path, 'r', encoding='utf-8') as f:
                            existing_data = json.load(f)
                        # Убеждаемся, что это список
                        if not isinstance(existing_data, list):
                            existing_data = [existing_data]  # преобразуем в список если нужно
                    except (json.JSONDecodeError, Exception):
                        existing_data = []
                else:
                    existing_data = []
                # Добавляем новые элементы
                existing_data.append(content)
                # Записываем обратно
                with open(path, 'w', encoding='utf-8') as f:
                    json.dump(existing_data, f, indent=4, ensure_ascii=False)
                logger.info(f"инфа успешно записана по пути {path} в режиме {mode}")  
                return True    
            elif mode == 'w':  # режим перезаписи
                # Просто записываем content как список
                with open(path, 'w', encoding='utf-8') as f:
                    json.dump(content, f, indent=4, ensure_ascii=False) 
                logger.info(f"инфа успешно записана по пути {path} в режиме {mode}")  
                return True
            else:
                logger.error(f"Неизвестный режим: {mode}. Используйте 'a' или 'w'")
                return False      
        except Exception as e:
                logger.error(f"Ошибка при записи в JSON {path}: {e}")
                return False

    @classmethod
    def write_info_csv(cls,path:str, mode:str, headers:list,content:list)->str|bool:
        '''на вход также подать заголовки для определения столбцов в csv файле'''
        try:
            with open(path, mode=mode, encoding='utf-8-sig', newline='') as file:
                writer = csv.writer(file, 
                        delimiter='|', 
                        quotechar='"',  
                        quoting=csv.QUOTE_MINIMAL,
                        lineterminator='\n')
                writer.writerow(headers)# запись заголовков
                for string in content:
                    writer.writerow(string) # запись инфы о продуктах
            logger.info(f"инфа успешно записана по пути{path}")
            return True
        except Exception as err:
            logger.warning(f"при записи инфы на {path}, произошла ошибка {err}")
            return False
    @classmethod
    def write_info_pdf(cls,path_to_load:str,mode:str,imgs_path_list:list)->bool:
        '''записыывает фотки в pfg формат, на вход принимает список с путями до изображений'''
        try:
            with open(path_to_load, mode=mode) as file:
                file.write(convert(imgs_path_list))
            logger.info(f"инфа успешно записана по пути{path_to_load}")
            return True
        except Exception as err:
            logger.warning(f"при записи инфы на {path_to_load}, произошла ошибка {err}")
            return False
        
        
class FileWriterAsync:
    '''Класс с Асинхроными! методами для записи инфы в разных вариантах:json, csv,html, binary'''
    @classmethod
    # асинхронные скрипты
    async def async_write_info_html(cls,path,mode,content:str):
        '''асинхроннно записывает html файлы по указанному пути'''
        try:
            async with aiofiles.open(path,mode=mode, encoding='utf-8') as async_file:
                await async_file.write(content)
                logger.info(f"Успешно сохранен: {path}")
                return True
        except Exception as err:
            logger.warning(f"при записи инфы на {path}, произошла ошибка {err}")
            return False
        
    @classmethod 
    async def async_write_info_json(cls,path,mode,content:dict):
        '''асинхроннно записывает dict файлы по указанному пути'''
        
        try:

            async with aiofiles.open(path,mode=mode, encoding='utf-8') as async_file:
                json_content = json.dumps(
                content, 
                ensure_ascii=False, 
                indent=2            # для читаемого форматирования
                )# сериализуем словарь в строку
                
                await async_file.write(json_content) # записывает строку
                logger.info(f"Успешно сохранен: {path}")
                return True
        except Exception as err:
            logger.warning(f"при записи инфы на {path}, произошла ошибка {err}")
            return False
            