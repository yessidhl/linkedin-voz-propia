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

## Cómo usarla

1. Copia la carpeta `skills/linkedin-voz-propia` en tus habilidades de Claude, o súbela como habilidad.
2. Llena `plantillas/voz.md` y `plantillas/reglas.md`. Si no sabes por dónde empezar, pégale a Claude tres textos tuyos y pídele que las llene contigo.
3. Edita `scripts/lexico.json` con tus propias muletillas y con los nombres o datos que no deben salir en tus publicaciones.

## Humanizador

La carpeta `skills/humanizador` trae una segunda habilidad: reescribe texto en español que suena a IA para que suene a su autor, sin cambiar lo que dice. Funciona en tres registros (académico, profesional y redes), toma la voz de dos o tres textos del propio autor y revisa 24 patrones de texto generado, del más fuerte al más débil. Es una adaptación al español de Humanizer (licencia MIT); el aviso está en `skills/humanizador/AVISO-LICENCIA.md`.

## Advertencia

Automatizar LinkedIn con bots o navegadores controlados va contra sus condiciones de uso y puede restringir la cuenta. Esta habilidad entrega textos listos para que los pegues tú.

## Autor

Brodny Herrera López · [brodnyherrera.com](https://brodnyherrera.com)

Licencia MIT.
