from requests import get
from itertools import batched
from bs4 import BeautifulSoup
import traceback
import logging


def url():
    return f"https://www.dottrinalavoro.it/tfr-il-coefficiente-di-rivalutazione"



def rivalutazione_tfr(dummy):

    def get_table_records():
        return lambda tag: tag.name == 'tr'

    try:
        response = get( url() )
        soup = BeautifulSoup(response.text, 'html.parser')
        entries = []
        # take the last coefficient or 'december'
        take_last = True
        for tr in soup.find_all( get_table_records() ):
            for year, month, _, coeff in batched( tr.find_all('td'), n=4 ):
                if take_last or month.get_text() == 'dicembre':
                    cs = coeff.get_text().strip().replace(',', '.')
                    if cs == '':
                        continue
                    else:
                        take_last = False
                    y = int(year.get_text())
                    c = float( cs )
                    entries[0:0] = [[y, c]]
        return entries

    except (Exception) as e:
        logging.error(traceback.format_exc())



# --- ESEMPIO D'USO ---
if __name__ == "__main__":
    data = rivalutazione_tfr('dummy')
    print( data )