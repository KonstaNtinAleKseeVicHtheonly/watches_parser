import os

import asyncio
from utils.os_utils import _extract_folder_files_path

from context_tools.reader_tools import FileReaderSync



# суета для поиска часов с наибольшей и наименьшей стоимостью
all_watches = FileReaderSync.json_reader(r"D:\vsc\projects\real_parsing_projects\casio_wathces_parser\info_rom_site\final_info\final_extracted_info.json")
# for elem in all_watches:
#     print(elem.keys())
#     break

def price_sorting(wathces:dict):
    raw_price = wathces['price']
    final_price = int(raw_price.replace(' ','')[:-1])
    return final_price
available_wathces = [elem for elem in all_watches if elem['price'] != 'не определена']
min_price = sorted(available_wathces, key=price_sorting)[0]
max_price = sorted(available_wathces, key=lambda value:int(value['price'].split()[0]))[-1]



print(min_price, max_price, sep='\n')
    


# min_price_wathces = sorted(all_watches, key= lambda value:int(value['price']) if value['price'].isdigit())[0]
# with open(r'D:\vsc\projects\real_parsing_projects\casio_wathces_parser\info_rom_site\urls_wtaches_to_parse.txt','r') as urls_file:
#     with open(r"D:\vsc\projects\real_parsing_projects\casio_wathces_parser\info_rom_site\urls_watches_final.txt", 'a') as final_file:
#         for elem in urls_file.readlines():
#             if len(elem) > 90:
#                 print(elem)
#                 break
#             final_file.write(elem)


# with open(r"D:\vsc\projects\real_parsing_projects\casio_wathces_parser\info_rom_site\urls_watches_final.txt", 'r') as final_file:
#         for elem in final_file.readlines():
#             if len(elem) > 90:
#                 print(elem)



# if __name__ == '__main__':
#     # перезаписывал слипшиеся строки в  файле с спаршенными ссылками            
#     with open(r'D:\vsc\projects\real_parsing_projects\casio_wathces_parser\info_rom_site\urls_wtaches_to_parse.txt','r') as urls_file:
#         with open(r'D:\vsc\projects\real_parsing_projects\casio_wathces_parser\info_rom_site\urls_watches_final.txt','r') as final_file:

#             # final_info = map(lambda value:value if len(value)<90 else ', '.join(['https' + elem for elem in value.split('https')[1:]]),urls_file)
#             # for elem in final_info:
#             #     if len(elem) > 100:
#             #         for sub_elem in elem.split(','):
#             #                     final_file.write(sub_elem.strip() + '\n')
#             #     else:
#             #         final_file.write(elem)
                
