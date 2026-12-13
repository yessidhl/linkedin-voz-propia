# Cambios

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/). Versiones con [SemVer](https://semver.org/lang/es/).

## 1.1.0 · 2026-12-12

### Agregado
- Instalación como plugin de Claude Code (`.claude-plugin/`).
- Pruebas automáticas de los revisores, de la especificación de Agent Skills y de los manifiestos, con GitHub Actions en Python 3.10, 3.12 y 3.13.
- Evaluaciones (`evals/evals.json`) para las dos habilidades.
- Modo diagnóstico en el humanizador: lista los patrones sin reescribir.
- Ejemplo de antes y después en el README.

### Cambiado
- `revisar_texto.py` se queda con la detección de señales; sale el puntaje.
- Detecta tríadas con adjetivos terminados en -dor y -dora («innovador»).
- Detecta enlaces sin barra final («miweb.com»).
- `revisar_archivo.py` ya no confunde nombres como «Claudia» con menciones de Claude.

## 1.0.0 · 2026-12-12

- Primera versión pública: habilidad de LinkedIn con cinco modos, revisores locales y humanizador en español.
