from worker import *
from clients import *


update( CsvReader('cfg/eom/re/buy/areas.csv', lines_to_skip = 1), wsclient_immobiliare_vendita, 'www/eom/re/buy' )

update( CsvReader('cfg/eom/pension-funds/fondofonte.csv'), wsclient_fondofonte, 'www/eom/pension-funds' )

update( CsvReader('cfg/eom/pension-funds/fondocometa.csv'), wsclient_fondocometa, 'www/eom/pension-funds' )

update( CsvReader('cfg/eom/tfr/rivalutazione_tfr.csv'), wsclient_dottrinalavoro, 'www/eom/tfr')