// Fuente única de las preguntas. Cada grupo se abre cuando el presentador llega a su lámina.
// Tipos: escala · texto · multi (max opcional) · unica · orden · matriz · horas · precio
(function () {
  const MOD22 = ['Pagos', 'WhatsApp Bot', 'Conciliación', 'Asistente IA', 'Asambleas', 'PQR', 'Mantenimiento',
    'Finanzas en tiempo real', 'Comunicaciones', 'Multas', 'Consumos', 'Reservas', 'Paquetería', 'Documentos',
    'Equipos', 'Contratistas', 'Cotizaciones', 'Contratos', 'Portería', 'Residentes', 'Inmuebles', 'Edificios'];
  const TRIO = ['Acertado', 'En parte', 'No aplica'];
  const RANGOS = [
    { v: 'r0', a: 0, b: 1500, l: 'Menos de $1.500' },
    { v: 'r1', a: 1500, b: 2500, l: '$1.500 – 2.500' },
    { v: 'r2', a: 2500, b: 3500, l: '$2.500 – 3.500' },
    { v: 'r3', a: 3500, b: 4500, l: '$3.500 – 4.500' },
    { v: 'r4', a: 4500, b: 6000, l: '$4.500 – 6.000' },
    { v: 'r5', a: 6000, b: 8000, l: '$6.000 – 8.000' },
    { v: 'r6', a: 8000, b: null, l: 'Más de $8.000' }
  ];
  const G = [
    { key: 'q-confianza', bloque: 'La presentación', titulo: '¿Le da confianza que Propiman no sea una administradora?',
      items: [{ id: 'confianza', tipo: 'escala', min: 1, max: 5, extremos: ['Nada', 'Total'] },
              { id: 'confianza_com', tipo: 'texto', label: '¿Por qué? (opcional)', ph: 'En sus palabras…' }] },
    { key: 'q-herramientas', bloque: 'La presentación', titulo: '¿Qué usa hoy para administrar?', ayuda: 'Marque todas las que apliquen.',
      items: [{ id: 'herramientas', tipo: 'multi', opciones: ['Software de facturación', 'Programa contable', 'Excel', 'WhatsApp personal', 'WhatsApp Business', 'Correo', 'Portal del banco', 'Tareas (ClickUp u otra)', 'Papel y planillas'] },
              { id: 'herramientas_otra', tipo: 'texto', label: '¿Otra? ¿Cuál software usa?', ph: 'Nombre del programa…', corto: true }] },
    { key: 'q-dolores', bloque: 'La presentación', titulo: '¿Cuál le duele más?', ayuda: 'Toque en orden: el primero que toque es el que más le duele.',
      items: [{ id: 'dolores', tipo: 'orden', opciones: ['Conciliar a mano', 'Cartera en Excel', 'Residentes a toda hora', 'Informes a última hora'] },
              { id: 'dolores_otro', tipo: 'texto', label: '¿Algún otro que no esté aquí?', ph: 'Opcional', corto: true }] },
    { key: 'q-modulos', bloque: 'La presentación', titulo: 'Los 3 módulos que más le servirían', ayuda: 'Elija hasta 3.',
      items: [{ id: 'modulos', tipo: 'multi', max: 3, opciones: MOD22 }] },
    { key: 'q-antes', bloque: 'La presentación', titulo: '¿Qué tan acertado es este cambio para su operación?',
      items: [{ id: 'antes', tipo: 'matriz', filas: ['Facturar', 'Recaudar y conciliar', 'Cartera', 'Residentes', 'Informes al consejo'], opciones: TRIO }] },

    { key: 'q-tamano', bloque: 'Su operación', titulo: 'Su administradora, en rangos', ayuda: 'No necesitamos cifras exactas.',
      items: [{ id: 'copropiedades', tipo: 'unica', label: 'Copropiedades', opciones: ['1 – 10', '11 – 30', '31 – 60', '61 – 100', 'Más de 100'] },
              { id: 'viviendas', tipo: 'unica', label: 'Viviendas en total', opciones: ['Menos de 1.000', '1.000 – 3.000', '3.000 – 8.000', '8.000 – 20.000', 'Más de 20.000'] },
              { id: 'equipo', tipo: 'unica', label: 'Personas en su equipo', opciones: ['1 – 3', '4 – 10', '11 – 25', '26 – 50', 'Más de 50'] }] },
    { key: 'q-horas', bloque: 'Su operación', titulo: '¿Cuántas horas a la semana se le van a su equipo en…?', ayuda: 'Un cálculo aproximado basta.',
      items: [{ id: 'horas', tipo: 'horas', filas: [['fact', 'Facturación'], ['conc', 'Recaudo y conciliación'], ['cart', 'Cartera y cobro'], ['res', 'Residentes y PQR'], ['inf', 'Informes al consejo']] }] },

    { key: 'q-gasto', bloque: 'El valor', titulo: 'Lo que paga hoy', ayuda: 'En herramientas para administrar, al mes y en total.',
      items: [{ id: 'gasto', tipo: 'unica', label: 'Gasto mensual en herramientas', opciones: ['Menos de $500 mil', '$0,5 – 1,5 millones', '$1,5 – 4 millones', '$4 – 10 millones', 'Más de $10 millones', 'No sé'] },
              { id: 'quien_paga', tipo: 'unica', label: '¿Quién lo paga?', opciones: ['La copropiedad', 'La administradora', 'Mixto'] }] },
    { key: 'q-modelo', bloque: 'El valor', titulo: '¿Cómo tendría más sentido cobrar?', ayuda: 'Toque en orden, del más lógico al menos lógico.',
      items: [{ id: 'modelo', tipo: 'orden', opciones: ['Por vivienda al mes', 'Por copropiedad, según su tamaño', 'Por módulo o servicio que use', 'Tarifa fija por administradora', 'Una base más un valor por vivienda'] },
              { id: 'traslado', tipo: 'unica', label: '¿Cuál se traslada más fácil al presupuesto de la copropiedad?', opciones: ['Por vivienda', 'Por copropiedad', 'Por módulo', 'Tarifa fija', 'Base + vivienda'] },
              { id: 'modelo_porque', tipo: 'texto', label: '¿Por qué?', ph: 'Opcional', corto: true }] },
    { key: 'q-precio', bloque: 'El valor', titulo: 'Precio por vivienda, al mes', ayuda: 'Cuatro preguntas sobre la misma escala. No hay respuesta correcta.',
      items: [{ id: 'precio', tipo: 'precio', ref: 80, opciones: RANGOS, filas: [
        ['barato', 'Tan barato que dudaría de la calidad'],
        ['ganga', 'Una buena compra'],
        ['caro', 'Empieza a ser caro, pero lo pensaría'],
        ['muy_caro', 'Tan caro que no lo consideraría']] }] },
    { key: 'q-servicios', bloque: 'El valor', titulo: '¿Qué espera incluido y qué pagaría aparte?',
      items: [{ id: 'servicios', tipo: 'matriz', filas: ['Recaudo y conciliación', 'Bot de WhatsApp y PQR', 'Asistente IA e informes', 'Asambleas', 'Mantenimiento'], opciones: ['Incluido', 'Pagaría aparte', 'No lo necesito'] }] },
    { key: 'q-arranque', bloque: 'El valor', titulo: 'El arranque y el compromiso',
      items: [{ id: 'migracion', tipo: 'unica', label: 'La migración de sus datos…', opciones: ['Debe ir incluida', 'Un pago único razonable', 'Depende del tamaño'] },
              { id: 'compromiso', tipo: 'unica', label: 'Prefiere…', opciones: ['Pago mensual', 'Anual con descuento', 'Primero un piloto'] }] },
    { key: 'q-afirmaciones', bloque: 'El valor', titulo: '¿Qué tan cierto es para usted?',
      items: [{ id: 'afirmaciones', tipo: 'matriz', filas: ['Pagaría más por algo que le quite horas a mi equipo', 'El consejo aprobaría este gasto si baja la mora', 'Prefiero un precio que crezca con mis copropiedades'], opciones: ['Acertado', 'En parte', 'No'] }] },
    { key: 'q-cierre', bloque: 'Para cerrar', titulo: 'Para cerrar',
      items: [{ id: 'dudas', tipo: 'texto', label: '¿Qué le haría dudar?', ph: 'Migración, costo, el equipo, el consejo…' },
              { id: 'siguiente', tipo: 'unica', label: 'El siguiente paso', opciones: ['Demo con su equipo', 'Piloto con una copropiedad', 'Lo pensamos', 'No por ahora'] },
              { id: 'referidos', tipo: 'texto', label: '¿A quién más le serviría?', ph: 'Otra administradora que conozca…', corto: true }] }
  ];
  window.PMV = { GRUPOS: G, RANGOS, porKey: Object.fromEntries(G.map(g => [g.key, g])) };
})();
