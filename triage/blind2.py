"""Prueba ciega DEFINITIVA (test). Escrita después de congelar el modelo y el léxico (2026-12-01).
Se mide una sola vez; no se ajusta nada con estos resultados. blind.py quedó como conjunto de desarrollo."""

TEST = [
    # ventas
    ("es", "ventas", "Apartamento para estudiantes", "Mi hijo va a estudiar en la universidad de Puerto Plata. ¿Tienen algo pequeño y seguro para el semestre que viene? ¿Qué incluye?"),
    ("es", "ventas", "¿Aceptan permuta?", "Tengo una casa en Santiago y me interesaría cambiarla por algo en la costa. ¿Ustedes manejan permutas o solo ventas?"),
    ("es", "ventas", "Local comercial", "Estamos abriendo una cafetería y buscamos un local en zona turística, unos 80 metros. ¿Me mandan lo que tengan?"),
    ("en", "ventas", "Moving from Boston", "We're relocating from Boston next spring with two dogs. Are there pet-friendly homes with a yard you could show us in March?"),
    ("en", "ventas", "Pre-construction units", "Do you represent any pre-construction projects? I'd like floor plans and the payment schedule for a one-bedroom."),
    ("en", "ventas", "Golf community", "Are there any villas inside a golf community that we could tour on our next visit? Budget is flexible."),
    # soporte
    ("es", "soporte", "Hormigas en la cocina", "Hay muchas hormigas en la cocina del apartamento. ¿Pueden mandar fumigación esta semana?"),
    ("es", "soporte", "Control del portón", "El control del portón del residencial no abre desde que cambiaron las baterías. ¿Dónde consigo uno nuevo?"),
    ("es", "soporte", "Cambio de titular", "Me casé y quiero que el contrato quede también a nombre de mi esposa. ¿Qué papeles necesitan?"),
    ("en", "soporte", "Hot water", "There's no hot water in the master bathroom since the weekend. The kitchen tap is fine. Can someone check the heater?"),
    ("en", "soporte", "Guest access", "My parents are visiting next week. How do I register them with the front gate so they can get in?"),
    ("en", "soporte", "Mold in closet", "I noticed some mold in the bedroom closet, probably from humidity. Could the building team treat it?"),
    # facturacion
    ("es", "facturacion", "Pago con tarjeta", "¿Puedo pagar la renta con tarjeta de crédito en vez de transferencia? ¿Tiene algún recargo?"),
    ("es", "facturacion", "Recibos de enero a junio", "Necesito los recibos de enero a junio para presentarlos en mi trabajo. ¿Me los pueden mandar juntos?"),
    ("es", "facturacion", "Atraso en el pago", "Este mes me retrasé unos días con la renta por un problema del banco. ¿Me cobran mora? Pago el viernes."),
    ("en", "facturacion", "Card payments", "Can I pay rent with a credit card instead of a bank transfer? Is there a surcharge?"),
    ("en", "facturacion", "Late payment", "I'll be a few days late with rent this month because my paycheck was delayed. Will there be a late fee?"),
    ("en", "facturacion", "Commission split", "For the sale we closed last month, when will the co-broker commission be paid out to our office?"),
    # spam
    ("es", "spam", "Herencia pendiente", "Soy abogado de un cliente fallecido con su mismo apellido. Hay 4,5 millones por reclamar. Envíe sus datos bancarios para iniciar."),
    ("es", "spam", "Seguidores reales", "Consiga 10.000 seguidores reales en Instagram para su inmobiliaria por solo 49 dólares. Resultados en 48 horas."),
    ("es", "spam", "Criptomonedas", "Invierta 250 dólares en nuestra plataforma de criptomonedas y reciba ganancias diarias garantizadas del 3 %."),
    ("en", "spam", "Inheritance claim", "I am the attorney of a deceased client who shares your last name. $4.5M is unclaimed. Send your bank details to proceed."),
    ("en", "spam", "10k real followers", "Get 10,000 real Instagram followers for your agency for only $49. Results in 48 hours."),
    ("en", "spam", "Crypto returns", "Invest $250 in our crypto platform and earn guaranteed daily returns of 3%."),
    # urgente
    ("es", "urgente", "El techo se está cayendo", "Con la lluvia se desprendió parte del techo de la terraza y hay pedazos en el piso. Los inquilinos están asustados, vengan a ver."),
    ("es", "urgente", "Huésped con fiebre alta", "El huésped de la villa tiene fiebre muy alta y no sabe a qué clínica ir. ¿Pueden ayudarlo de inmediato?"),
    ("es", "urgente", "Aguas negras en el patio", "Se desbordó el séptico y hay aguas negras en todo el patio. Los niños no pueden salir. Necesitamos un camión hoy."),
    ("en", "urgente", "Ceiling collapsed", "Part of the terrace ceiling came down in the rain and there's debris on the floor. The tenants are scared, please come."),
    ("en", "urgente", "Guest has high fever", "The guest at the villa has a very high fever and doesn't know which clinic to go to. Can you help immediately?"),
    ("en", "urgente", "Sewage overflow", "The septic tank overflowed and there's sewage all over the yard. We need a truck out here today."),
]
