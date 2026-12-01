# Nota de tratamiento de datos · Triaje de correo

**Qué se lee:** los correos nuevos de la bandeja indicada por el cliente, con permisos de solo lectura y creación de borradores.

**Qué se guarda:** identificador del correo, categoría, confianza, borrador generado y registro de aprobación (quién, qué, cuándo). El contenido completo no se copia a otro servidor salvo que el cliente lo pida por escrito.

**Dónde:** en la cuenta de correo del cliente (borradores) y en un registro cifrado en un servidor del cliente o de Jeiperd Solutions, según contrato.

**Cuánto tiempo:** registros de aprobación 90 días; se borran antes si el cliente termina el servicio.

**IA:** Claude de Anthropic vía API, con la instrucción de tratar el correo solo como datos. Anthropic no entrena con datos enviados por API según sus condiciones comerciales vigentes; el cliente puede revisarlas.

**Envío:** nunca automático. Solo sale lo que una persona aprobó, y solo si el texto no cambió desde la aprobación.

**Revocar:** el cliente puede quitar los permisos desde Google o Microsoft en cualquier momento; el sistema deja de funcionar al instante.

**Borrado:** a pedido del cliente, en 7 días hábiles, con confirmación por escrito.
