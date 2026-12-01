"""Prueba ciega: 30 correos escritos aparte, con redacción nueva, después de fijar el léxico.
No se usan para entrenar ni para ajustar nada. Es la cifra de precisión que se publica."""

BLIND = [
    # ventas
    ("es", "ventas", "Pregunta por el penthouse", "Buenas, ¿todavía tienen el penthouse con vista al mar que publicaron en Instagram? Quisiera saber cuánto piden y si se puede negociar."),
    ("es", "ventas", "Inversión en Sosúa", "Tengo un capital para invertir en un apartamento que pueda rentar a turistas. ¿Qué me recomiendan en Sosúa y cuánto deja al año?"),
    ("es", "ventas", "Casa para mi mamá", "Mi madre regresa al país y queremos comprarle una casita de una planta cerca del hospital. ¿Pueden enseñarnos algo el fin de semana?"),
    ("en", "ventas", "Beachfront lots?", "Do you have any beachfront lots for sale near Cabarete? We want to build a small house. What would a quarter acre cost?"),
    ("en", "ventas", "Condo for winters", "My wife and I spend winters in the Caribbean. Is there a furnished condo we could see in January? Ideally walking distance to the beach."),
    ("en", "ventas", "Investment property", "I'm looking at buying something to put on Airbnb. Which areas give the best occupancy, and what are the HOA costs usually?"),
    # soporte
    ("es", "soporte", "La nevera hace ruido", "Desde ayer la nevera del apartamento hace un ruido fuerte y gotea un poco por debajo. ¿Quién se encarga de eso?"),
    ("es", "soporte", "Clave del wifi", "Llegamos bien al apartamento pero no encontramos la clave del internet. ¿Nos la pasan, por favor?"),
    ("es", "soporte", "Renovar el arrendamiento", "Mi arrendamiento termina en marzo y quiero quedarme otro año. ¿Cómo hacemos la renovación?"),
    ("en", "soporte", "Washer not draining", "The washing machine in unit 4B stops mid-cycle and doesn't drain. Could someone take a look this week?"),
    ("en", "soporte", "Parking spot", "We were told the unit includes a parking spot but the guard says it's assigned to someone else. Can you sort it out?"),
    ("en", "soporte", "Extend my stay", "I'd like to stay two more months after my contract ends. What do I need to do?"),
    # facturacion
    ("es", "facturacion", "No me llegó el comprobante", "Pagué la mensualidad por el banco el día 3 y todavía no tengo el comprobante fiscal. ¿Lo pueden emitir con mi RNC?"),
    ("es", "facturacion", "Monto incorrecto", "Me cobraron 1.450 dólares y lo acordado eran 1.200. Por favor corrijan el monto y me avisan."),
    ("es", "facturacion", "Depósito de garantía", "Ya entregué el apartamento hace un mes y no me han devuelto el depósito. ¿Para cuándo estaría?"),
    ("en", "facturacion", "Security deposit", "I moved out five weeks ago and still haven't gotten my security deposit back. When will it be released?"),
    ("en", "facturacion", "Wrong amount billed", "This month I was billed $1,450 but my agreement says $1,200. Please correct it and let me know."),
    ("en", "facturacion", "Tax document", "My accountant needs a statement of all the rent I paid in 2026. Can you send one?"),
    # spam
    ("es", "spam", "Préstamos aprobados al instante", "Préstamos personales aprobados en minutos sin revisar su historial. Conteste este mensaje y le depositamos hoy."),
    ("es", "spam", "Felicidades, fue seleccionado", "Usted fue elegido para un crucero con todo pagado. Solo debe cubrir los impuestos en el enlace adjunto."),
    ("es", "spam", "Base de datos de compradores", "Vendemos una base de 50.000 correos de compradores de inmuebles en EE. UU. Precio especial esta semana."),
    ("en", "spam", "Pre-approved loan", "You're pre-approved for a $25,000 personal loan with no credit check. Reply now and get funds today."),
    ("en", "spam", "Buy 50k buyer emails", "We sell a list of 50,000 verified real estate buyer emails. Special price this week only."),
    ("en", "spam", "Your parcel is on hold", "Your package could not be delivered. Pay the $1.99 redelivery fee at the link below to release it."),
    # urgente
    ("es", "urgente", "Se fue la luz y hay olor a quemado", "En el apartamento se fue la luz y sale olor a quemado del panel eléctrico. Estamos afuera esperando. ¿Qué hacemos?"),
    ("es", "urgente", "Robo en la villa", "Anoche entraron a la villa y se llevaron cosas. La puerta del patio quedó rota. Necesitamos que alguien venga ahora mismo."),
    ("es", "urgente", "Firma antes del mediodía", "El banco dice que si no recibe la carta de la inmobiliaria antes del mediodía se cae el préstamo. Por favor respondan rápido."),
    ("en", "urgente", "Burning smell from panel", "Power went out and there's a burning smell coming from the electrical panel. We're waiting outside. What should we do?"),
    ("en", "urgente", "Break-in last night", "Someone broke into the villa last night and the patio door is smashed. We need someone over immediately."),
    ("en", "urgente", "Bank needs letter by noon", "The bank says the mortgage falls through unless they get your letter before noon. Please respond quickly."),
]
