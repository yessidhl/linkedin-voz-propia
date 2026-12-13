# LinkedIn con voz propia

Una habilidad para Claude, en español, que ayuda a escribir y revisar lo que publicas en LinkedIn sin que suene a plantilla ni a texto generado.

Escribe y revisa. **No publica.** Tú lees, decides y publicas.

## Qué hace

| Modo | Para qué |
| --- | --- |
| Publicación propia | Una idea tuya convertida en publicación, con dos opciones de primera línea. |
| Comentario | Comentarios de 2 a 4 frases, con postura y sin muletillas, en el idioma del post. |
| Compartir con opinión | Cuándo y cómo compartir el post de alguien de tu red y etiquetarlo sin que parezca pesca de reacciones. |
| Respuestas | El orden para responder en tus propios posts durante la primera hora. |
| Plan quincenal | Qué publicar, cuándo y con quién conversar en las próximas dos semanas. |
| Análisis | Qué funcionó y qué no, con números comparables. |
| Perfil | Puntaje de 100 por partes y reescritura de lo que más pierde. |
| Carrusel | Texto lámina por lámina y la publicación que lo acompaña. |
| Reutilizar | De un texto largo, varias publicaciones que se sostienen solas. |
| Mensajes directos | Invitaciones y primeros mensajes sin vender, con dos seguimientos como máximo. |
| Bandeja | Ordena mensajes e invitaciones y propone respuestas solo donde vale la pena. |
| Embudo | Cada publicación con un objetivo y un siguiente paso; balance por quincena. |
| Riesgo | Revisa nombres, confidencialidad, afirmaciones sin prueba y coherencia con la hoja de vida. |
| Prueba de la firma | Si el texto lo podría firmar cualquiera, le falta algo tuyo. |
| Accesibilidad e idiomas | Texto alternativo para imágenes y versión en inglés cuando sirve. |
| Reciclar | Lo que funcionó vuelve en otro formato, con algo nuevo. |
| Relaciones | A quién de tu red no has vuelto a ver, y con quién conversar esta semana. |
| Revisión antes de publicar | Dos scripts que revisan el texto y los archivos. |

## Los revisores

Corren en tu equipo, con la biblioteca estándar de Python. **No se conectan a internet ni envían tus textos a ningún servicio.**

```bash
python3 skills/linkedin-voz-propia/scripts/revisar_texto.py borrador.txt
python3 skills/linkedin-voz-propia/scripts/revisar_texto.py borrador.txt --tipo comentario
python3 skills/linkedin-voz-propia/scripts/revisar_texto.py borrador.txt --limpiar
python3 skills/linkedin-voz-propia/scripts/revisar_archivo.py imagen.png carrusel.pdf video.mp4
```

- **revisar_texto.py** marca caracteres invisibles, guiones largos, aperturas genéricas, palabras de catálogo, el giro «no es X, es Y» repetido, tríadas de adjetivos, emojis, exceso de hashtags, enlaces en el cuerpo, el largo y los datos sin confirmar, y da un puntaje de 0 a 100 con cinco comprobaciones locales (ritmo, concreción, catálogo, huella y voz). No es un detector de IA ni consulta ninguno. Solo limpia por su cuenta los caracteres invisibles; lo demás te lo devuelve para que lo reescribas con criterio.
- **revisar_archivo.py** lee los metadatos de imágenes, PDF y videos y avisa si traen credenciales de contenido (C2PA) o menciones de herramientas de IA. Solo informa.

Ningún script puede garantizar que un texto «no parezca IA». Quitan los rastros mecánicos; la voz es tuya.

## La bitácora

`bitacora.py` guarda en archivos CSV, en tu equipo, las historias que ya contaste y cuándo (para no repetirlas), los resultados medidos a la misma edad, las personas clave de tu red y la prioridad de los posts donde vale la pena comentar. Tampoco se conecta a nada.

```bash
python3 skills/linkedin-voz-propia/scripts/bitacora.py historia lista
python3 skills/linkedin-voz-propia/scripts/bitacora.py resultado informe --seguidores 1000
python3 skills/linkedin-voz-propia/scripts/bitacora.py persona pendientes --dias 14
python3 skills/linkedin-voz-propia/scripts/bitacora.py priorizar candidatos.csv
```

## Cómo usarla

1. Copia la carpeta `skills/linkedin-voz-propia` en tus habilidades de Claude, o súbela como habilidad.
2. Llena `plantillas/voz.md` y `plantillas/reglas.md`. Si no sabes por dónde empezar, pégale a Claude tres textos tuyos y pídele que las llene contigo.
3. Edita `scripts/lexico.json` con tus propias muletillas y con los nombres o datos que no deben salir en tus publicaciones.

## Advertencia

Automatizar LinkedIn con bots o navegadores controlados va contra sus condiciones de uso y puede restringir la cuenta. Esta habilidad entrega textos listos para que los pegues tú.

## Autor

Brodny Herrera López · [brodnyherrera.com](https://brodnyherrera.com)

Licencia MIT.
