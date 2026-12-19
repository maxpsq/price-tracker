from requests import get
from itertools import batched
from bs4 import BeautifulSoup
from epoch import last_day_of_month
import traceback
import logging


def url():
    return f"https://www.dottrinalavoro.it/tfr-il-coefficiente-di-rivalutazione"

MONTHS = {
    'dicembre': 12,
    'novembre': 11,
    'ottobre': 10,
    'settembre': 9,
    'agosto': 8,
    'luglio': 7,
    'giugno': 6,
    'maggio': 5,
    'aprile': 4,
    'marzo': 3,
    'febbraio': 2,
    'gennaio': 1
}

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
            for year_tag, month_tag, _, coeff_tag in batched( tr.find_all('td'), n=4 ):
                month = month_tag.get_text()
                try: 
                    m = MONTHS[month]
                except KeyError:
                    continue
                year = year_tag.get_text()
                coeff = coeff_tag.get_text().strip().replace(',', '.')
                if take_last or m == 12:
                    if coeff == '':
                        continue
                    else:
                        take_last = False
                    d = f"{last_day_of_month( int(year), m ):%Y-%m-%d}"
                    c = float( coeff )
                    entries[0:0] = [[d, c]]
        return entries

    except (Exception) as e:
        logging.error(traceback.format_exc())



# --- ESEMPIO D'USO ---
if __name__ == "__main__":
    data = rivalutazione_tfr('dummy')
    print( data )