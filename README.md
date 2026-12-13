# LinkedIn con voz propia

[![Pruebas](https://github.com/yessidhl/linkedin-voz-propia/actions/workflows/pruebas.yml/badge.svg)](https://github.com/yessidhl/linkedin-voz-propia/actions/workflows/pruebas.yml)
![Licencia MIT](https://img.shields.io/badge/licencia-MIT-blue)
![Español](https://img.shields.io/badge/idioma-espa%C3%B1ol-orange)

Dos habilidades para Claude, escritas en español desde el principio:

- **linkedin-voz-propia** ayuda a escribir y revisar lo que publicas en LinkedIn sin que suene a plantilla.
- **humanizador** reescribe texto que suena a IA para que suene a su autor, sin cambiar lo que dice.

Escriben y revisan. **No publican.** Tú lees, decides y publicas.

## Instalación

**Claude Code, como plugin**

```text
/plugin marketplace add yessidhl/linkedin-voz-propia
/plugin install linkedin-voz-propia@voz-propia
```

**Cualquier agente compatible con Agent Skills**

```bash
npx skills add yessidhl/linkedin-voz-propia
```

**Claude.ai y Claude Desktop.** Descarga el `.skill` de la última [versión publicada](https://github.com/yessidhl/linkedin-voz-propia/releases) y súbelo como habilidad.

**A mano.** Copia `skills/linkedin-voz-propia` y `skills/humanizador` en tu carpeta de habilidades.

## Antes y después

Este borrador ([`tests/muestras/marcado.txt`](tests/muestras/marcado.txt)) es el tipo de texto que se ve todos los días:

```text
En el mundo actual, el liderazgo es más importante que nunca — y no es una moda, es una necesidad.
No se trata de dar órdenes, sino de inspirar.
Un líder auténtico, innovador y resiliente potencia el talento de su equipo y genera impacto.
...
#Liderazgo #Talento #Equipos #Cultura #Futuro
```

El revisor lo devuelve así:

```text
[ALTO] 1 guiones largos (—). Reescribe con coma, punto o paréntesis.
[ALTO] Apertura genérica: «en el mundo actual»
[ALTO] El giro «no es X, es Y» aparece 2 veces. Máximo una por texto.
[MEDIO] Palabra de catálogo: «clave», «sin duda»
[MEDIO] Tríada de adjetivos: auténtico, innovador, resiliente. Revisa si dice algo concreto.
[MEDIO] 5 hashtags. Máximo 3.
[BAJO] No cierra con una pregunta para el lector.

3 de prioridad alta. No está listo para programar.
```

Y la versión reescrita con una historia concreta ([`tests/muestras/limpio.txt`](tests/muestras/limpio.txt)) empieza así:

```text
El martes, en la reunión de las ocho, una analista nueva pidió la palabra antes que nadie.
Llevaba tres semanas en el equipo y traía una hoja con los doce reclamos que se repetían cada mes.
```

No tiene señales de prioridad alta. La diferencia no está en cambiar palabras: está en contar algo que pasó.

## Qué hace

| Modo | Para qué |
| --- | --- |
| Publicación propia | Una idea tuya convertida en publicación, con dos opciones de primera línea. |
| Comentario | Comentarios de 2 a 4 frases, con postura y sin muletillas, en el idioma del post. |
| Compartir con opinión | Cuándo y cómo compartir el post de alguien de tu red y etiquetarlo sin pescar reacciones. |
| Respuestas | El orden para responder en tus propios posts durante la primera hora. |
| Revisión antes de publicar | Dos scripts que revisan el texto y los archivos. |

El **humanizador** trabaja en tres registros (académico, profesional y redes), toma la voz de dos o tres textos del autor y revisa 24 patrones de texto generado. Tiene un modo diagnóstico que solo señala, sin reescribir.

## Los revisores

Corren en tu equipo con la biblioteca estándar de Python. **No se conectan a internet ni envían tus textos a ningún servicio**, y una prueba automática lo comprueba en cada cambio.

```bash
python3 skills/linkedin-voz-propia/scripts/revisar_texto.py borrador.txt
python3 skills/linkedin-voz-propia/scripts/revisar_texto.py borrador.txt --tipo comentario
python3 skills/linkedin-voz-propia/scripts/revisar_texto.py borrador.txt --limpiar
python3 skills/linkedin-voz-propia/scripts/revisar_archivo.py imagen.png carrusel.pdf video.mp4
```

- **revisar_texto.py** marca caracteres invisibles, guiones largos, aperturas genéricas, palabras de catálogo, el giro «no es X, es Y» repetido, tríadas de adjetivos, emojis, exceso de hashtags, enlaces en el cuerpo, el largo y los datos sin confirmar. No es un detector de IA ni consulta ninguno. Solo limpia por su cuenta los caracteres invisibles; lo demás te lo devuelve para que lo reescribas con criterio.
- **revisar_archivo.py** lee los metadatos de imágenes, PDF y videos y avisa si traen credenciales de contenido (C2PA) o menciones de herramientas de IA. Solo informa; no modifica archivos.

Ningún script puede garantizar que un texto «no parezca IA». Quitan los rastros mecánicos; la voz es tuya.

## Personalízala

1. Llena `plantillas/voz.md` y `plantillas/reglas.md`. Si no sabes por dónde empezar, pégale a Claude tres textos tuyos y pídele que las llene contigo.
2. Edita `scripts/lexico.json` con tus muletillas y, en `vigilar`, con los nombres o datos que no deben salir en tus publicaciones.

## Calidad

- `tests/` prueba los revisores, valida cada `SKILL.md` contra la [especificación de Agent Skills](https://agentskills.io/specification) y revisa que los manifiestos del plugin coincidan.
- Cada habilidad trae `evals/evals.json` con casos y aserciones para medirla con skill-creator.
- Los cambios se anotan en [CHANGELOG.md](CHANGELOG.md). Para contribuir, mira [CONTRIBUTING.md](CONTRIBUTING.md).

## Advertencia

Automatizar LinkedIn con bots o navegadores controlados va contra sus condiciones de uso y puede restringir la cuenta. Estas habilidades entregan textos listos para que los pegues tú.

El humanizador es una adaptación al español de Humanizer (licencia MIT); el aviso está en `skills/humanizador/AVISO-LICENCIA.md`.

## Autor

Brodny Herrera López · [brodnyherrera.com](https://brodnyherrera.com) · Licencia MIT.
