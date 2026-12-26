# Constitución de La Ñapa

## Core Principles

### I. Primero el celular

- Toda pantalla DEBE diseñarse y revisarse primero a 360 px de ancho, sin desplazamiento horizontal.
- Las zonas táctiles DEBEN medir al menos 44 × 44 px.
- Los campos de texto DEBEN usar letra de 16 px o más.

**Razón:** casi todos los vecinos entran desde el celular, muchos con Android de gama media.

### II. Liviana para datos limitados

- Cada sección DEBE descargarse solo cuando se visita.
- Las fotos de productos DEBEN comprimirse a WebP, con un máximo de 800 px.
- Solo se cargan los pesos de letra que se usan.
- Toda dependencia nueva DEBE justificarse en el plan, incluido cuánto pesa para el usuario.

**Razón:** cada descarga innecesaria le cuesta datos al vecino.

### III. Español sencillo y cercano

- Todo texto visible DEBE estar en español, tratar de "tú" y usar frases cortas, sin tecnicismos.
- Los mensajes de error NO DEBEN culpar al usuario.
- Los precios DEBEN mostrarse en pesos colombianos, con punto de miles y sin decimales
  (`$12.000`), usando la función `cop` de `src/lib/formato.ts`.

**Razón:** la app debe sentirse como un vecino que te trae el pedido.

### IV. Claves y datos protegidos (NO NEGOCIABLE)

- La clave `service_role` de Supabase NUNCA va en el frontend, en una variable `VITE_*` ni en el
  repositorio. El frontend usa solo la clave pública (`anon`).
- Los archivos `.env` con valores reales NO DEBEN subirse a GitHub.
- Toda tabla accesible desde el frontend DEBE tener activada la seguridad por filas (RLS), con
  políticas para cada rol: cliente, tienda, domiciliario y administrador.
- Las respuestas de Supabase NO DEBEN guardarse en la caché de la PWA.

**Razón:** `service_role` se salta todos los permisos, y la clave pública queda a la vista de
cualquiera. Sin RLS, los datos de los vecinos quedarían expuestos.

### V. Interfaz consistente y completa

- `DESIGN.md` manda en colores, letras, espacios, componentes y tono. Los cambios de diseño se
  hacen primero allí.
- Se DEBEN reutilizar los componentes de `src/components` antes de crear otros.
- Toda pantalla que cargue datos DEBE tener estado de carga, vacío y error.

**Razón:** una app pareja y que siempre explica lo que pasa genera confianza.

## Restricciones técnicas y de diseño

- Tecnología base: React, Vite, TypeScript, Tailwind y Supabase, como PWA instalable. Cambiarla
  exige una enmienda.
- Zonas de servicio: El Danubio, Hogares Soacha, Prado Vega y Ciudad Verde.
- El verde es el único color de acción. El amarillo se reserva para la "ñapa" y nunca es botón
  principal.
- Los íconos de interfaz son de Lucide. No se usan emojis como íconos.

## Flujo de trabajo y calidad

- Cada función nueva sigue el orden: especificación, plan, tareas, implementación y revisión final.
  Los ajustes pequeños de texto o estilo pueden hacerse directamente.
- La especificación describe qué se necesita y por qué. La tecnología va en el plan.
- Antes de dar una función por terminada, `npm run build` y `npm run lint` DEBEN pasar, y sus
  pantallas DEBEN revisarse a 360 px en modo claro y oscuro.

## Governance

- Esta constitución prevalece sobre las demás prácticas del proyecto. `DESIGN.md` detalla el
  diseño; si se contradicen, se corrige uno de los dos antes de seguir.
- **Enmiendas:** se hacen con `/speckit-constitution`, explican el motivo y requieren la aprobación
  de la persona dueña del proyecto.
- **Versiones:** MAYOR si se elimina o redefine un principio; MENOR si se agrega o amplía uno;
  PARCHE si solo se aclara la redacción.
- **Cumplimiento:** cada plan DEBE comprobar estos principios antes de programar. Toda excepción
  se justifica por escrito en el plan. El principio IV no admite excepciones.

**Version**: 1.0.0 | **Ratified**: 2026-12-26 | **Last Amended**: 2026-12-26
