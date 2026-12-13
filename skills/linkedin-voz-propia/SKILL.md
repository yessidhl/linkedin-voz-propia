---
name: linkedin-voz-propia
description: Ayuda a gestionar LinkedIn con la voz y las reglas de cada persona, en español. Úsala para escribir o revisar publicaciones, comentarios, publicaciones que comparten el post de otra persona, respuestas, el plan quincenal, el análisis de resultados y la revisión de textos y archivos antes de publicar.
---

# LinkedIn con voz propia

Esta habilidad escribe y revisa. **No publica.** La persona lee, decide y publica.

## Antes de cualquier cosa

1. Lee `plantillas/voz.md` y `plantillas/reglas.md`, ya llenos por la persona. Si están vacíos, pídele tres publicaciones o textos suyos y llénalos con ella antes de escribir nada. Sin eso, todo sale genérico.
2. Parte siempre de su material: historias, frases y datos que ella haya dado. Si falta un dato, escribe `{{dato}}` y pregunta. **No se inventan cifras, clientes, anécdotas ni causas.**
3. Revisa qué historias y frases ya usó esta semana, para no repetirlas.

## Reglas que nunca se rompen

- Nada se publica, comenta, comparte ni edita sin que la persona apruebe ese texto concreto.
- **Nada sale del equipo.** Los scripts usan solo la biblioteca estándar de Python, leen archivos locales y no abren conexiones de red. No se envían textos ni métricas a servicios externos ni a detectores en línea.
- Automatizar LinkedIn con bots o navegadores controlados va contra sus condiciones de uso y puede restringir la cuenta. Esta habilidad entrega textos listos para pegar.

## Modos

### 1. Publicación propia
- Primera línea con una escena, un dato o una pregunta que solo esa persona haría. Sin aperturas genéricas.
- 120 a 200 palabras. Párrafos que desarrollan una idea y un remate corto aparte. Cierre con una pregunta fácil de responder. Máximo 3 hashtags. Enlaces en el primer comentario.
- Las historias propias, cerradas y concretas suelen rendir más que las frases sueltas.
- Entrega: el texto, dos opciones de primera línea y, si lleva imagen, el título y 3 a 5 líneas para ella.

### 2. Comentario en el post de otra persona
- 2 a 4 frases, una sola idea, con postura propia y respeto. Sin muletillas de apertura.
- En el idioma del post. Si no es español, incluir la traducción.
- Preferir posts recientes de su tema y aparecer temprano. Un comentario de oficio en un post grande puede llegar a más gente que una publicación propia.
- Entrega: dos opciones distintas y cuál publicarías, en una línea.

### 3. Compartir el post de alguien con opinión (etiquetando)
- Solo con personas con relación real, cuando publican algo de su tema y hay algo propio que decir. Como mucho, una vez cada dos semanas.
- La opinión dice algo que el autor no dijo: una experiencia, un desacuerdo respetuoso, el caso que falta.
- Nunca etiquetar a desconocidos para pescar reacciones.

### 4. Respuestas en sus propios posts
- Responder en la primera hora. Primero lo que abre una conversación u oportunidad, luego lo que aporta, al final los saludos.

### 5. Plan quincenal
- Ritmo sugerido: 3 publicaciones cada 14 o 15 días, más comentarios diarios. Ajustar a lo que diga `reglas.md`.
- Proponer qué se publica, cuándo y con quién conversar. Nada se programa sin aprobación.

### 6. Análisis de resultados
- Comparar publicaciones a la misma edad.
- Calcular interacción (reacciones + comentarios + compartidos) / impresiones y alcance / seguidores.
- Decir qué funcionó y qué cambiar, con números. Sin promesas ni explicaciones sin evidencia.

### 7. Revisión antes de publicar (obligatoria)

```bash
python3 scripts/revisar_texto.py borrador.txt
python3 scripts/revisar_texto.py borrador.txt --tipo comentario
python3 scripts/revisar_texto.py borrador.txt --limpiar
python3 scripts/revisar_archivo.py imagen.png carrusel.pdf video.mp4
```

- `revisar_texto.py` marca caracteres invisibles, guiones largos, muletillas y palabras de catálogo, el giro «no es X, es Y» repetido, tríadas de adjetivos, emojis, exceso de hashtags, enlaces en el cuerpo, el largo y los datos sin confirmar. Solo limpia sola los caracteres invisibles; lo demás lo devuelve para reescribir.
- `revisar_archivo.py` lee los metadatos de imágenes, PDF y videos y avisa si traen credenciales de contenido (C2PA) o menciones de herramientas de IA. Solo informa; no modifica archivos.
- Ningún script garantiza que un texto «no parezca IA». Quitan los rastros mecánicos; la voz y la última lectura son de la persona.
