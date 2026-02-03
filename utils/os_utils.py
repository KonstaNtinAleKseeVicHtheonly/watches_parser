'''скрипт для поиска всевоможных путей до файлов, папок'''
import os
from logger.logger_configuration import setup_logging

logger = setup_logging()



def _extract_folder_files_path(path_to_folder)->list[str]:
    '''возвращает в списке инфу о путях до всех файлов в папке'''
    if not  os.path.exists(path_to_folder):
        logger.warning(f"папки по пути {path_to_folder} не существует")
        return False
    paths_lst:list[str] = []
    try:
        for current_path in os.listdir(path_to_folder):
            file_path = os.path.join(path_to_folder,current_path)
            paths_lst.append(file_path)
        logger.info("пути до файлов успешно найдены")
        return paths_lst
    except Exception as err:
        logger.warning(f"произошла ошибка при поиске путей до файлов внутри папки {path_to_folder} : {err}")
