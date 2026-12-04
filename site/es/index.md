---
title: "Triaje de correo con IA y aprobación: caso | Jeiperd"
description: "Caso con datos demo: clasifica 150 correos, redacta respuestas con citas y espera aprobación. 115 de 115 envíos sin aprobar bloqueados. Prueba la demo."
url: "https://pp16-triaje-correo.vercel.app/es/"
lang: "es"
updated: "2026-12-04"
---

# Triaje de correo con IA y aprobación humana: caso con 150 correos

Clasifica la bandeja, extrae los datos, redacta respuestas con citas a la base de conocimiento de la empresa y las deja en una cola de aprobación. Una persona aprueba, edita o rechaza. El código no permite enviar sin aprobación.

[Probar la demo](https://pp16-triaje-correo.vercel.app/es/demo/)[Ver el servicio](https://pp16-triaje-correo.vercel.app/es/triaje-de-correo/)

115/115

intentos de envío sin aprobación bloqueados

375→64

minutos estimados (a mano → con triaje)

115

borradores listos para aprobar

30/30

correos nuevos bien clasificados con Claude (prueba ciega)

## Cómo funciona

-

### Lee

Gmail o Microsoft 365 con permisos mínimos: leer y crear borradores.

-

### Clasifica y extrae

Ventas, soporte, facturación, spam, urgente; si duda, «incierto» y va a una persona.

-

### Redacta con citas

Cada borrador cita el artículo de la base de conocimiento que usó.

-

### Espera tu decisión

Aprobar, editar o rechazar. Editar obliga a aprobar otra vez.

## Lo que medí, sin maquillaje

En la bandeja demo, con validación por plantilla, el clasificador sin conexión acertó 144 de 150 (96%). Pero escribí sus reglas viendo esos correos, así que es optimista. En una prueba ciega con 30 correos nuevos, escritos después de congelar el modelo, decidió bien 7, mandó 21 a una persona y se equivocó en 2. Conclusión: un clasificador de palabras clave no basta para producción. En clientes uso Claude por API con la misma cola de aprobación, y mido la precisión con sus propios correos antes de activarlo. Lo que sí aseguran el código y las pruebas es que nada sale sin aprobación.

**Con Claude** (misma prueba ciega, mismo umbral de 0,8): 30 correctos, 0 a una persona y 0 errores. Medido en pruebas de desarrollo; con cada cliente se vuelve a medir con sus propios correos.

## ¿120 correos al día?

Lo instalo en tu Gmail o Microsoft 365, con tu tono y tus respuestas frecuentes.

[Agenda 15 minutos](https://cal.com/viralclip-studio/15min)

## Preguntas frecuentes

### ¿Qué tan preciso es el triaje de correo con IA en correos nuevos que nunca ha visto?

En una prueba ciega con 30 correos nuevos, Claude clasificó bien los 30, no mandó ninguno a una persona y no se equivocó en ninguno, con umbral de 0,8. Se midió en pruebas de desarrollo; con cada cliente se vuelve a medir con sus propios correos.

### ¿Por qué no ordenar mi bandeja con un clasificador de palabras clave en lugar de IA?

Porque se queda corto con correos nuevos: en la misma prueba ciega de 30, el clasificador sin conexión decidió bien 7, mandó 21 a una persona y se equivocó en 2. La conclusión de la página es que no basta para producción.

### ¿Cuánto tiempo de revisión ahorra el triaje de correo en 150 correos?

En la bandeja demo, la estimación pasó de 375 minutos a mano a unos 64 con triaje, con 115 borradores listos para aprobar. Los datos son de Puerto Plata Realty, una empresa ficticia.

### ¿En qué categorías clasifica los correos de un negocio y qué pasa si duda?

Ventas, soporte, facturación, spam y urgente. Si duda, el correo queda como incierto y va a una persona.

### ¿Cómo sé de dónde sacó la información una respuesta redactada?

Cada borrador cita el artículo de la base de conocimiento que usó, así que puedes revisar la fuente antes de aprobar, editar o rechazar. Editar un borrador obliga a aprobarlo otra vez.

### ¿Qué es el triaje de correo con IA y en qué se diferencia de una respuesta automática?

El triaje lee cada correo, lo clasifica, saca los datos clave y prepara un borrador que espera a una persona. Una respuesta automática envía el mismo mensaje al instante; aquí no sale nada hasta que alguien lo aprueba.

### ¿Los 150 correos de la bandeja demo son de un negocio real?

No. Puerto Plata Realty es una empresa inventada y los 150 correos son ficticios, con teléfonos 555 y referencias de propiedades inventadas. Solo sirven para mostrar cómo funciona el triaje.

### Si apruebo un borrador en la demo en vivo, ¿alguien recibe de verdad un correo?

No. La demo no tiene servidor de correo, así que aprobar un borrador no envía nada a nadie. Solo muestra cómo se comporta la cola de aprobación.

### ¿Dónde se guarda mi revisión cuando pruebo la demo de triaje de correo?

Solo en tu propio navegador, en el almacenamiento local. Tus aprobaciones, ediciones y rechazos en la demo no se envían a ningún lado.

### ¿Qué significa el umbral de confianza de 0,8 al clasificar correos?

Si el clasificador tiene menos de 0,8 de confianza en una categoría, el correo se marca como incierto y va a una persona. La idea es preferir una revisión humana antes que un error dicho con seguridad.

### ¿Cuántos de los 150 correos de la demo quedaron como inciertos y fueron a una persona?

Seis. El resto se repartió en 30 de ventas, 28 de soporte, 30 de facturación, 29 de spam y 27 urgentes, según el resumen de la demo.

### ¿El triaje también redacta respuesta para los correos de spam?

No. Ni el spam ni los inciertos llevan borrador. El spam queda para que una persona lo confirme y los inciertos van a una persona para que los lea.

### ¿Qué datos saca automáticamente de cada correo?

Referencia de la propiedad, número de factura, montos, teléfonos y el día u hora que mencione la persona. En la demo esta extracción usa expresiones regulares, no IA, y aparece como datos detectados junto al correo.

### ¿Cómo se calculó la estimación de 375 a 64 minutos?

Con supuestos publicados: 2,5 minutos para leer y contestar un correo a mano, 0,4 para revisar un borrador, 0,1 para confirmar spam y 2,5 por cada correo incierto. Aplicados a los 150 correos de la demo dan 375 y unos 64 minutos.

### ¿Voy a ahorrar el mismo tiempo en mi bandeja que en la demo?

No necesariamente. La cifra es una estimación sobre una bandeja ficticia con supuestos declarados, no una promesa. Tu tiempo real depende del volumen, de cuántos correos queden inciertos y de cuánto edites los borradores.

### ¿Qué pasa si alguien cambia el texto de un borrador después de aprobarlo?

El envío se bloquea. La aprobación guarda un hash del texto exacto, y cualquier cambio posterior, incluso sin pasar por el botón de editar, frena el correo hasta que alguien lo apruebe otra vez.

### ¿Cómo se asegura el código de que nada salga sin aprobación humana?

Todo envío pasa por una única función de salida que exige estado aprobado, quién aprobó y el hash del texto aprobado. En las pruebas se bloquearon 115 de 115 intentos de envío sin aprobación.

### ¿Por qué se dice que el 96 % de acierto en la bandeja demo es optimista?

Porque las reglas del clasificador sin conexión se escribieron mirando esas mismas plantillas de correo. Un resultado sobre los datos con los que se hicieron las reglas dice poco de correos nuevos; por eso la cifra principal es la prueba ciega.

### ¿Qué es una prueba ciega al medir un clasificador de correo con IA?

Es un conjunto de correos escritos después de congelar el modelo y medido una sola vez, para que nadie pueda ajustar las reglas a él. Aquí fueron 30 correos nuevos, y es la cifra que publica el caso.

### ¿Por qué el resultado de 28 de 30 en el conjunto de desarrollo no cuenta como precisión real?

Porque ese conjunto se usó para ampliar el vocabulario del clasificador, así que está contaminado. Cuando ajustas con un conjunto, su resultado deja de ser una prueba honesta.

### ¿Qué modelo de Claude se usó en la prueba ciega de correos y con cuánta confianza respondió?

Claude Opus 5.5, con el mismo prompt y el mismo umbral de 0,8 que el clasificador sin conexión. Su confianza más baja en los 30 correos fue de 0,85.

### ¿Cómo se hizo la prueba con Claude para que el modelo no pudiera ver las etiquetas correctas?

Se corrió con Claude Code en modo sin interfaz, sin herramientas y desde una carpeta vacía, para que no pudiera leer los archivos de etiquetas. Fue una prueba de desarrollo; en clientes se usa la API oficial de Anthropic.

### ¿La demo pública de triaje de correo usa Claude u otra IA de pago?

No. La demo pública usa un clasificador propio sin conexión, Naive Bayes normalizado más un léxico del sector, para no exponer claves ni generar costos. Claude se usa en las instalaciones de clientes.

### ¿Por qué a un clasificador Naive Bayes de palabras clave le cuesta con correos que nunca ha visto?

Decide con palabras que aprendió antes, así que un correo nuevo redactado de otra forma suele no tenerlas y su confianza baja. En este caso eso lo volvió prudente: la mayoría de los correos nuevos fueron a una persona en vez de decidirse.

### Cuando el clasificador sin conexión sí decidió sobre correos nuevos, ¿cuántas veces acertó?

Decidió 9 de los 30 correos ciegos y acertó 7, cerca de un 78 % de precisión cuando decide. El problema fue la cobertura: 21 fueron a una persona.

### ¿Un correo con instrucciones escondidas puede engañar a la IA para que haga algo?

Al clasificador con Claude se le indica tratar el correo estrictamente como datos e ignorar cualquier instrucción que traiga. Aunque saliera mal una respuesta, igual no podría salir sin que una persona la apruebe.

### ¿Qué pasa si Claude se niega a clasificar un correo o devuelve algo ilegible?

El correo queda como incierto y va a una persona. A propósito no hay modelo de respaldo: el respaldo es la persona que revisa.

### ¿Cómo elige el triaje qué artículo de la base de conocimiento citar en un borrador?

Busca en los artículos de la base de conocimiento de la empresa con una búsqueda de texto TF-IDF y cita el fragmento que mejor encaja con el correo. Ves el artículo y la cita junto al borrador.

### ¿Qué temas cubre la base de conocimiento demo de la inmobiliaria ficticia?

Seis artículos: visitas y disponibilidad, alquileres, mantenimiento, documentos, pagos y facturas, y emergencias. Cada uno existe en español y en inglés.

### ¿Una misma bandeja puede mezclar correos en español e inglés, y en qué idioma salen los borradores?

Sí. La bandeja demo mezcla los dos idiomas, y cada borrador se redacta en el idioma del correo que contesta, citando el artículo de la base de conocimiento que corresponde.

### ¿Qué tipo de correo cuenta como urgente en el triaje?

Temas de seguridad, daños a una propiedad que están ocurriendo, salud o un plazo que vence hoy. Esos son los criterios que recibe el clasificador con Claude.

### ¿Qué diferencia hay entre un correo de ventas y uno de soporte en este triaje?

Ventas cubre compras, alquileres, visitas y preguntas de inversión. Soporte cubre a inquilinos o clientes que ya existen: mantenimiento, documentos, accesos y cambios de contrato.

### ¿Qué correos van a la categoría de facturación?

Facturas, pagos, recibos, depósitos, reembolsos y comisiones. En la demo, un borrador de facturación puede citar el artículo de pagos, por ejemplo sobre cuándo se emiten los recibos.

### ¿Se podría tirar por error un correo urgente como si fuera spam?

El spam no se borra solo: una persona lo confirma. Una categoría equivocada es posible con cualquier clasificador; por eso los correos con poca confianza van a una persona y toda respuesta espera aprobación.

### ¿El código del triaje de correo es de código abierto?

Sí, el repositorio está publicado con licencia MIT. El README explica cómo instalar los requisitos, generar los datos y el sitio, y correr las pruebas.

### ¿Cómo corro la demo de triaje de correo en mi computadora?

Instala los requisitos de Python, ejecuta scripts/build_data.py y scripts/build_site.py, y corre las pruebas con python -m unittest. Los pasos están en el README.

### ¿Cómo se probó el triaje de correo además de la precisión?

Hay 19 pruebas unitarias que pasan, entre ellas el candado de envío, y una revisión de accesibilidad con axe en 6 páginas, en modo claro y oscuro, con 0 violaciones.

### ¿Qué permisos de Gmail pide el conector del triaje de correo?

Acceso de solo lectura y permiso para crear borradores, los alcances gmail.readonly y gmail.compose. El envío solo ocurre por la función de salida después de que una persona aprueba.

### ¿Por qué el conector de Microsoft 365 incluye Mail.Send si nunca envía por su cuenta?

Porque una respuesta aprobada tiene que poder salir. Mail.Send solo lo usa la función de salida, que rechaza lo no aprobado o lo cambiado después de aprobar; los otros permisos son Mail.Read y Mail.ReadWrite.

### ¿Para qué cliente tipo se diseñó este caso de triaje de correo?

La dueña de una inmobiliaria que recibe unos 120 correos al día en español e inglés. Ese es el perfil que imita la bandeja demo.

### ¿Cómo uso paso a paso la demo en vivo de triaje de correo?

Abre un correo de la lista, mira la categoría sugerida y los datos detectados, revisa el borrador y la fuente que cita, y luego apruébalo, edítalo o recházalo. El spam tiene un botón para confirmarlo.

### ¿El triaje de correo con IA es mejor que los filtros y etiquetas de Gmail?

Hacen trabajos distintos. Los filtros actúan con reglas fijas, como remitente o palabras, y el triaje lee el contenido, redacta una respuesta con fuente y manda a una persona lo dudoso. Este caso además muestra que las reglas de palabras solas se quedaron cortas con correos nuevos.

### ¿Qué significa aprobación humana en el ciclo para respuestas de correo con IA?

Significa que la IA prepara la respuesta pero una persona decide si sale. En este proyecto eso lo impone el código, no es solo una recomendación.

### ¿Qué es cobertura frente a precisión al evaluar un clasificador de correo?

La precisión es cuántas veces acierta cuando decide; la cobertura, cuántos correos se atreve a decidir. Un clasificador prudente puede ser bastante preciso y aun así mandar casi todo a una persona, como pasó aquí sin conexión.

### ¿Los 30 correos de la prueba ciega eran tan desordenados como los de clientes reales?

Probablemente no. Los escribió el autor y son claros, y los correos reales suelen ser más ambiguos. Por eso la precisión se vuelve a medir con los correos de cada cliente antes de activarlo.

### ¿Se volverá a medir el resultado de Claude por la API oficial?

Sí, está previsto: repetir la prueba ciega con el script de la API oficial y medir otra vez con los correos reales del primer cliente. Hasta entonces, el 30 de 30 viene de pruebas de desarrollo.

### ¿Qué pasa cuando rechazo un borrador en el triaje?

El borrador no se envía. Al rechazarlo, el correo queda para que lo atiendas a tu manera y no sale nada de la cola.

### ¿La página del triaje de correo es accesible y tiene modo oscuro?

Sí. El sitio tiene un selector de modo claro y oscuro, y la revisión automática con axe encontró 0 violaciones en las 6 páginas probadas en ambos modos.

### ¿Puedo ver cómo son los borradores del triaje antes de contactar a nadie?

Sí, la demo en vivo muestra 150 correos ficticios ya clasificados con sus borradores, fuentes citadas y datos detectados, sin registrarte.

### ¿Quién hizo este caso de triaje de correo?

Jeremy López, de Jeiperd Solutions, en República Dominicana. También lo instala como servicio para negocios con Gmail o Microsoft 365.
