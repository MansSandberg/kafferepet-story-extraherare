import json
from bs4 import BeautifulSoup
import re

f = open('feed.json')
jsonOut = open('kafferepet.json', 'w')
   
data = json.load(f)
utdata = []
with open('kafferepet.csv', 'w') as filUt:

    filUt.write('Avsnitt;Länk\n')
    for episode in reversed(data['rss']['channel']['item']):
        print(episode)
        titel = episode['title']
        pubDate = episode['pubDate']
        description = episode['description']
        mp3 = episode['link']

        print(description)
        

        soup = BeautifulSoup(description, 'html.parser')
        paragraphs = soup.find_all('p')
        texts = [p.get_text() for p in paragraphs]

        regex = re.compile("(\d*\:\d*:?\d*.*)")
        filtered_list = [item for item in texts if regex.match(item)]
        if len(filtered_list) == 0:
            filtered_list = re.findall("(\d{1,2}(?::\d{1,2}){1,2} - .*?)(?=\d{1,2}(?::\d{1,2}){1,2} - |<br)", description, re.S)

        print(filtered_list)
        print('\n')


        # Definiera ett tomt objekt för att lagra informationen
        episode_obj = {
            "title": None,
            "storys": []
        }


        filUt.write(titel + '; '+ mp3+ '\n')
        episode_obj['title'] = titel
        for story in filtered_list:
           tidskod_namn = story.split('-')
           if len(tidskod_namn) >= 2:
                tidskod = tidskod_namn[0].strip()
                namn = tidskod_namn[1].strip()
                filUt.write(tidskod + ';' + namn + '\n')
                episode_obj["storys"].append({"namn": namn, "tidskod": tidskod})
        filUt.write(';\n')
        utdata.append(episode_obj)
        
         
  
f.close()
utjson = json.dumps(utdata)
print(utjson)
jsonOut.write(utjson)