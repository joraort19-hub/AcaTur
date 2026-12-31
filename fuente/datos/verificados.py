"""Sello «Verificado en persona». Se llena con el archivo que exporta el modo verificador de la app (#verificar) o con el tablero.
Formato: id del lugar → fecha de la visita. Solo entra quien fue al sitio y comprobó que está abierto y bien ubicado."""
import json, pathlib
f = pathlib.Path(__file__).parent / 'verificados.json'
VERIFICADOS = {x['id']: x['fecha'] for x in json.loads(f.read_text('utf8')) if x.get('abierto')} if f.exists() else {}
