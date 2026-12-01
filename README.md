# Triaje de correo con aprobación humana (PP16) · nada sale sin ti

Clasifica la bandeja (ventas, soporte, facturación, spam, urgente; «incierto» si duda), extrae los datos clave, redacta respuestas con citas a la base de conocimiento de la empresa y las deja en una **cola de aprobación**. Una persona aprueba, edita o rechaza. **El código no permite enviar sin aprobación** y las pruebas lo verifican.

Demo en vivo: https://pp16-triaje-correo.vercel.app/es/demo/ · caso: https://pp16-triaje-correo.vercel.app/es/ · servicio: https://pp16-triaje-correo.vercel.app/es/triaje-de-correo/

> **Es una demo**: "Puerto Plata Realty" es una empresa inventada y los 150 correos son ficticios (teléfonos 555, referencias inventadas). La demo no tiene servidor de correo: no envía nada.

![Escritorio claro](docs/capturas/escritorio-claro.png)
![Demo](docs/capturas/demo.png)
![Móvil oscuro](docs/capturas/movil-oscuro.png)

**Cliente tipo:** dueña de una inmobiliaria con 120 correos al día en español e inglés.

## Resultados medidos (`verificacion/resultados.json`)
| Medición | Resultado |
|---|---|
| Intentos de envío sin aprobación | 115 de 115 bloqueados; 0 enviados |
| Envío tras editar un borrador aprobado sin volver a aprobar | bloqueado |
| Bandeja demo (150, validación por plantilla) | 144 correctos, 6 a una persona, 0 errores (96 %) — optimista: las reglas se escribieron viendo esas plantillas |
| Conjunto de desarrollo (30) | 28/30 — contaminado: se usó para ampliar el léxico |
| **Prueba ciega (30 correos nuevos, medida una vez)** | **7 correctos, 21 a una persona, 2 errores** |
| Tiempo estimado (supuestos publicados) | 375 → ~64 minutos |
| Accesibilidad (axe, 6 páginas, claro y oscuro) | 0 violaciones |
| Pruebas unitarias | 19/19 OK |

**Lectura honesta:** el criterio de ≥ 90 % de clasificación **no se cumple** con el clasificador sin conexión en correos nuevos. Es prudente (manda a una persona lo que no entiende) pero no basta para producción. En clientes se usa `triage/llm.py` (Claude por API, salida estructurada, «incierto» si duda o se niega) y se mide con sus correos antes de activarlo. Lo que está garantizado es la cola: nada sale sin aprobación.

## Arquitectura
```
Gmail / Microsoft 365 (permisos mínimos)  ─►  clasificar (offline NB+léxico | Claude)  ─►  extraer datos
        ─►  borrador + cita a kb/*.md (TF-IDF)  ─►  ApprovalQueue  ─►  Outbox.send() solo si aprobado y sin cambios
```
- `triage/outbox.py`: única puerta de salida; exige estado aprobado, aprobador y hash del texto aprobado.
- `triage/connectors/`: Gmail (`gmail.readonly`, `gmail.compose`) y Graph (`Mail.Read`, `Mail.ReadWrite`, `Mail.Send` solo vía Outbox).
- `triage/llm.py`: clasificador con Claude para clientes (no se ejecuta en la demo).

## Cómo correrlo
```
pip install -r requirements.txt
python scripts/build_data.py
python scripts/build_site.py
python -m unittest discover -s tests -t .
```

Material de venta: [docs/](docs) (contrato con límite de responsabilidad, nota de datos, plantilla de propuesta, textos para Upwork/Contra/Workana).

Autor: Jeremy López · Jeiperd Solutions · English: [README.en.md](README.en.md) · Licencia MIT
