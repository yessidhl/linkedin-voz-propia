# Cómo contribuir

Gracias por querer mejorar estas habilidades. Tres reglas antes de abrir un cambio:

1. **Nada sale del equipo.** Los scripts usan solo la biblioteca estándar de Python y no abren conexiones de red. Una prueba lo verifica.
2. **Nada se publica solo.** Las habilidades escriben y revisan; la persona decide y publica.
3. **No se prometen textos «indetectables».** El objetivo es que el texto suene a quien lo firma.

## Antes de enviar

```bash
python3 -m unittest discover tests -v
```

- Si agregas una señal al léxico, escríbela en minúsculas en `scripts/lexico.json` y agrega un caso en `tests/`.
- Si cambias una habilidad, actualiza su `evals/evals.json` y anota el cambio en `CHANGELOG.md`.
- Los ejemplos deben ser inventados y genéricos: sin nombres reales, empresas ni datos de clientes.

Los reportes de falsos positivos son muy bienvenidos: abre un issue con la frase y por qué no debería marcarse.
