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

### 8. Perfil
- Revisa titular, «Acerca de», experiencia, destacados, servicios y «En busca de empleo» con esta pauta de 100 puntos: titular que dice nivel, áreas y credenciales (15); primeras tres líneas del «Acerca de» que enganchan solas (15); un resultado concreto y verificable (10); método o forma de trabajar propia (10); experiencia actual completa y coherente con la hoja de vida (10); destacados con lo mejor arriba (10); servicios activos y descritos (10); foto, portada y enlace a la web (10); datos sin contradicciones entre secciones (10).
- Entrega el puntaje por parte, lo que más puntos pierde primero y la reescritura propuesta. la persona aprueba antes de cambiar nada.

### 9. Carrusel (documento PDF)
- 5 a 8 láminas en 1080 × 1350. La portada promete algo concreto; cada lámina dice una sola cosa; la última invita a conversar o lleva a la web.
- Entrega el texto de cada lámina y la publicación que lo acompaña. El PDF pasa por `revisar_archivo.py` antes de subirlo.

### 10. Reutilizar contenido
- De un texto largo (una carta, una columna, una charla, una transcripción) saca 3 a 5 publicaciones que se sostengan solas, sin repetir la misma idea ni la misma historia en la misma quincena.
- Si el texto es de un libro sin publicar, solo paráfrasis y citas cortas.

### 11. Mensajes directos e invitaciones
- Invitación de máximo 200 caracteres, con una razón real y concreta para conectar. Primer mensaje sin vender. Como máximo dos seguimientos, espaciados.
- Nunca inventar una conexión en común, un evento compartido o haber leído algo que no se leyó. Los mensajes los envía la persona, uno por uno.

### 12. Bandeja de entrada
- Ordena mensajes e invitaciones en: oportunidad (empleo, cliente, alianza), reclutador, colega, pedido, publicidad o automático.
- Para cada uno, una línea con qué es y por qué, y un borrador de respuesta solo para los que vale la pena contestar. Nada se envía sin aprobación.

### 13. Embudo hacia los objetivos
- Cada publicación lleva un objetivo marcado (empleo, consultoría, libro o relación) y un siguiente paso para quien se interese: el primer comentario con el enlace a una herramienta o página de la web, o una pregunta que invite a escribir.
- En cada quincena, revisar el balance con `bitacora.py resultado informe`: que ningún objetivo quede sin publicaciones dos quincenas seguidas.
- El perfil cierra el camino: titular, destacados y el enlace a la web tienen que responder «¿y esta persona qué hace por mí?».

### 14. Revisión de riesgo antes de publicar
- Nombres de personas o empresas que no deben aparecer, información confidencial de empleadores o clientes, afirmaciones sin prueba, temas de salud o política, y datos que no coinciden con la hoja de vida (fechas, cifras, cargos).
- Si algo de eso aparece, se marca y se pregunta. No se suaviza a escondidas.

### 15. Prueba de la firma
- Reemplaza mentalmente el nombre del autor por el de otra persona de su sector. Si el texto sigue funcionando igual, le falta algo que solo la persona puede decir: una historia, un dato, una frase propia o una postura. Se agrega antes de seguir.

### 16. Accesibilidad e idiomas
- Toda imagen o lámina lleva texto alternativo de una o dos frases que diga lo que muestra.
- Cuando una pieza interese a reclutadores o clientes de fuera, se ofrece una versión en inglés sencilla y directa, sin frases que la persona no diría en una entrevista.

### 17. Reciclar lo que funcionó
- Cada 60 a 90 días, la idea que mejor rindió vuelve en otro formato (de texto a carrusel, de comentario a publicación, de publicación a artículo), con algo nuevo. No se vuelve a publicar igual.
- Un comentario que llegó lejos (uno con miles de impresiones) es materia prima para una publicación propia.

### 18. Relaciones
- La red cercana pesa más que el algoritmo. Cada semana, `bitacora.py persona pendientes --dias 14` muestra con quién no ha habido contacto, y parte de los comentarios va a esas personas, cuando tengan algo de su tema.
- Después de cada interacción importante: `bitacora.py persona agregar "Nombre"`.

## Bitácora local

`scripts/bitacora.py` guarda en `datos/` (CSV) las historias y cuándo se usaron, los resultados medidos a la misma edad, las personas clave y la prioridad de los posts candidatos para comentar. No se conecta a nada.

```bash
python3 scripts/bitacora.py historia lista
python3 scripts/bitacora.py historia usar galleta-horno --donde "post 6-ene"
python3 scripts/bitacora.py resultado agregar --fecha 2027-01-06 --tipo publicacion --formato imagen --tema competencias --objetivo consultoria --horas 24 --impresiones 80 --reacciones 3 --comentarios 1
python3 scripts/bitacora.py resultado informe --seguidores 1000
python3 scripts/bitacora.py persona pendientes --dias 14
python3 scripts/bitacora.py priorizar candidatos.csv
```

Rutina: anotar cada historia que se use, cada resultado a las 24 horas y a los 3 días, y antes de proponer comentarios, priorizar los candidatos.

### 7. Revisión antes de publicar (obligatoria)

```bash
python3 scripts/revisar_texto.py borrador.txt
python3 scripts/revisar_texto.py borrador.txt --tipo comentario
python3 scripts/revisar_texto.py borrador.txt --limpiar
python3 scripts/revisar_texto.py antes.txt --comparar despues.txt
python3 scripts/revisar_archivo.py imagen.png carrusel.pdf video.mp4
```

- `revisar_texto.py` marca caracteres invisibles, guiones largos, muletillas y palabras de catálogo, el giro «no es X, es Y» repetido, tríadas de adjetivos, emojis, exceso de hashtags, enlaces en el cuerpo, el largo y los datos sin confirmar, y da un puntaje de 0 a 100 con cinco comprobaciones locales: ritmo, concreción, catálogo, huella y voz. Solo limpia sola los caracteres invisibles; lo demás lo devuelve para reescribir.
- `revisar_archivo.py` lee los metadatos de imágenes, PDF y videos y avisa si traen credenciales de contenido (C2PA) o menciones de herramientas de IA. Solo informa; no modifica archivos.
- Ningún script garantiza que un texto «no parezca IA». Quitan los rastros mecánicos; la voz y la última lectura son de la persona.
