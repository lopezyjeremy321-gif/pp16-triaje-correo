# Decisiones · PP16

1. **Demo sin IA de pago.** La demo pública usa un clasificador propio (Naive Bayes normalizado + léxico del sector) para no exponer claves ni generar costos. En clientes se usa Claude (`triage/llm.py`).
2. **Medición honesta en tres niveles.** Validación por plantilla (optimista), conjunto de desarrollo (contaminado al ampliar el léxico) y prueba ciega escrita después de congelar el modelo, medida una vez. La cifra que se publica es la ciega: 7 correctos, 21 a persona, 2 errores. No se maquilla.
3. **Umbral 0,8 → «incierto».** Preferimos mandar a una persona antes que equivocarnos con confianza.
4. **Candado de envío con hash.** Aprobar guarda el hash del texto; cualquier cambio posterior (incluso sin pasar por "editar") bloquea el envío.
5. **Sin modelo de respaldo en `llm.py`.** Si Claude rechaza o no puede responder, el correo va a una persona: ese es el respaldo.
6. **Permisos mínimos.** Gmail: `readonly` + `compose`; Graph: `Mail.Read`, `Mail.ReadWrite`, y `Mail.Send` solo usado por Outbox.
7. **Diseño "carta y mar".** Newsreader (serif editorial: el correo como carta) + Figtree; azul de Puerto Plata con coral. Las categorías tienen color propio con contraste AA comprobado.
8. **Estado de la demo en localStorage**: es por navegador y no se envía a ningún lado.
