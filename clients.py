from bitclient import borsa_italiana
from immobiliareclient import immobiliare_prezzi_vendita, immobiliare_prezzi_affitto
from fondofonteclient import fondo_fonte
from fondocometaclient import fondo_cometa
from dottrinalavoroclient import rivalutazione_tfr


def wsclient_bit(ws_code):
    return lambda start_since: borsa_italiana(ws_code, start_since)


def wsclient_immobiliare_vendita(ws_code):
    return lambda start_since: immobiliare_prezzi_vendita(ws_code)

def wsclient_immobiliare_affitto(ws_code):
    return lambda start_since: immobiliare_prezzi_affitto(ws_code)


def wsclient_fondofonte(ws_code):
    return lambda start_since: fondo_fonte(ws_code)

def wsclient_fondocometa(ws_code):
    return lambda start_since: fondo_cometa(ws_code)


def wsclient_dottrinalavoro(ws_code):
    return lambda start_since: rivalutazione_tfr(ws_code)