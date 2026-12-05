"""Comparar la salida real de la consulta DAX con las referencias, sin dependencias."""
import argparse
import csv
import math
from pathlib import Path

parser = argparse.ArgumentParser()
parser.add_argument('resultado', help='CSV o TSV exportado/copiado de la consulta DAX')
parser.add_argument('--referencia', default='docs/parte3/anexo_B_validacion.csv')
parser.add_argument('--salida', default='docs/parte3/anexo_B_validacion_completado.csv')
a = parser.parse_args()


def read_table(path):
    with open(path, encoding='utf-8-sig', newline='') as f:
        sample = f.read(8192)
        f.seek(0)
        dialect = csv.Sniffer().sniff(sample, delimiters=',;\t')
        reader = csv.DictReader(f, dialect=dialect)
        return [{k.strip().strip('[]'): v for k, v in row.items()} for row in reader]


ref = read_table(a.referencia)
actual = read_table(a.resultado)
if any('Caso' not in r or 'Valor_PowerBI' not in r for r in actual):
    raise SystemExit('La salida debe contener Caso y Valor_PowerBI.')
keys = [r['Caso'] for r in actual]
if len(keys) != len(set(keys)):
    raise SystemExit('Hay casos duplicados en la salida de Power BI.')
expected = {r['Caso'] for r in ref}
if set(keys) != expected:
    raise SystemExit(f'Casos faltantes: {sorted(expected - set(keys))}; adicionales: {sorted(set(keys) - expected)}')
lookup = {r['Caso']: r['Valor_PowerBI'].strip() for r in actual}
for r in ref:
    val = lookup[r['Caso']]
    r['Valor_PowerBI'] = val
    r['Diferencia'] = ''
    if r['Referencia'] == '':
        ok = val.upper() == 'BLANK'
        r['Explicacion'] = 'BLANK esperado' if ok else 'Se esperaba BLANK explícito'
    else:
        try:
            num = float(val)
            diff = num - float(r['Referencia'])
            ok = math.isfinite(num) and abs(diff) <= float(r['Tolerancia'])
            r['Diferencia'] = format(diff, '.17g')
            r['Explicacion'] = 'Dentro de tolerancia' if ok else 'Revisar contexto, tipos o fórmula'
        except ValueError:
            ok = False
            r['Explicacion'] = 'Se esperaba un número no formateado'
    r['Estado'] = 'OK' if ok else 'ERROR'
Path(a.salida).parent.mkdir(parents=True, exist_ok=True)
with open(a.salida, 'w', encoding='utf-8-sig', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(ref[0]))
    w.writeheader()
    w.writerows(ref)
errors = [r['Caso'] for r in ref if r['Estado'] != 'OK']
print(f'Controles DAX: {len(ref)-len(errors)}/{len(ref)} aprobados. Salida: {a.salida}')
if errors:
    print('Revisar:', ', '.join(errors))
    raise SystemExit(1)
