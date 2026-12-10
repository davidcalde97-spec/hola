"""Genera landing/preview-privada.html a partir de landing/index.html: la misma página sin
<!doctype>, <html>, <head> ni <body>, que es el formato que pide la vista previa privada."""
import os, re
aqui = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(aqui, '..', 'landing', 'index.html'), encoding='utf-8').read()
partes = re.findall(r'<!--ARTIFACT:INICIO-->(.*?)<!--ARTIFACT:FIN-->', src, flags=re.S)
assert len(partes) == 2, 'se esperaban dos bloques marcados'
open(os.path.join(aqui, '..', 'landing', 'preview-privada.html'), 'w', encoding='utf-8').write('\n'.join(p.strip() for p in partes) + '\n')
print('preview-privada.html lista')
