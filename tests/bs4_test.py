import os
from bs4 import BeautifulSoup

for elem in os.listdir(r"D:\vsc\projects\real_parsing_projects\startups_parsing_project\info_rom_site\startapps_info"):
       file_path = os.path.join(r"D:\vsc\projects\real_parsing_projects\startups_parsing_project\info_rom_site\startapps_info", elem)
       print(file_path)

# print(len(os.listdir(r"D:\vsc\projects\real_parsing_projects\startups_parsing_project\info_rom_site\startapps_info")))


with open(r"D:\vsc\projects\real_parsing_projects\startups_parsing_project\info_rom_site\startapps_info\abdullin-erp.txt",'r', encoding='utf-8') as file:
    hz = file.read()
    soup = BeautifulSoup(hz,'lxml')
    meta_info = soup.find('meta',attrs={'name':'description'})
    link_info = soup.find('link', rel='canonical').get('href')
    print(meta_info)