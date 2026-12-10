# Propiman · Sesión de valor con administradoras

Presentación interactiva para conversaciones con administradoras de propiedad horizontal: el presentador comparte su pantalla en la llamada y el invitado responde desde su celular. Sin precios de Propiman: el invitado elige rangos.

| Pantalla | Quién | Qué hace |
|---|---|---|
| `index.html` | Invitado (celular o computador) | Entra con su nombre; ve solo la pregunta de la lámina actual; sus respuestas se guardan solas. |
| `presentador.html` | Presentador (clave) | Las láminas a pantalla completa; al avanzar abre la pregunta en el celular del invitado y muestra sus respuestas en vivo. Flechas para avanzar, `F` pantalla completa, `O` oculta el resumen en vivo. Exportar respuestas (.md) y Reiniciar. |

- Sesión: `?s=<id>` (por defecto la de `js/config.js`). Práctica sin backend: `?demo=1` en las dos pantallas (clave `admin`, mismo navegador).
- Preguntas: `js/preguntas.js` (fuente única). Láminas: `deck/build_deck.py` genera `presentador.html` y el PDF (`PMV_SALIDA=<carpeta> python3 -I deck/build_deck.py`).
- Backend: Supabase (proyecto compartido, tablas `pmv_`). Correr `supabase/schema.sql` y crear la sesión con el bloque del final (clave con hash; no escribirla en documentos).

## Seguridad
- El navegador solo tiene la llave anon (pública por diseño). Las tablas tienen RLS y sin permisos directos: todo pasa por funciones que validan sesión, participante, nombre de pregunta y tamaño.
- La clave del presentador se guarda con bcrypt y se valida en el servidor; los resultados solo salen con la clave.
- Todo texto del invitado se escapa al pintarlo. `noindex` en las dos páginas.
