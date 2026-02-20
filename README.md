# ALF — Spanish Syllabifier & Stress Detector

Proyecto académico en Python para separación silábica y estimación de sílaba tónica en palabras en español mediante reglas y expresiones regulares.

## Tecnologías
- Python 3
- Expresiones regulares (`re`)

## Archivos
- `silabador.py`: reglas de corte silábico.
- `entonar.py`: reglas para estimar acentuación/sílaba tónica.
- `main.py`: ejemplo mínimo de ejecución.

## Ejecución
```bash
python main.py
# o con palabra personalizada
python main.py murciélago
```

## Ejemplo
Entrada: `murciélago`
Salida esperada (aprox): sílabas + vocal tónica marcada en mayúscula.

Nota: si se pasa una palabra sin tilde explícita, el módulo aplica reglas generales de acentuación.

## Nota
Uso académico/educativo.
