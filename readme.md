# Odoom 2 - Classic Doom inside Odoo 17

Este módulo integra el legendario juego **Doom 2** directamente en el backend de Odoo 17 utilizando el emulador **JS-DOS** y tecnología WebAssembly (WASM).

## 🚀 Características
- **Acción de Cliente Nativa**: Se integra como una vista más de Odoo.
- **Aislamiento por Iframe**: El juego corre en un entorno controlado para no afectar el rendimiento ni el CSS de la interfaz de Odoo.
- **Configuración CSP**: Incluye un controlador con políticas de seguridad relajadas específicamente para permitir la ejecución de WASM y Scripts Inline necesarios para el emulador.
- **Look Retro**: Renderizado pixelado optimizado para mantener la estética original.

## 🛠 Instalación

1. **Dependencias de Archivos**:
   Asegúrate de tener los siguientes archivos en la carpeta `static/`:
   - `static/lib/js-dos/js-dos.js` y sus archivos asociados (wdosbox.wasm, etc).
   - `static/roms/bundle.jsdos` (Este es el archivo que contiene el juego Doom 2 configurado para DOSBox).
   - `static/description/icon.png` para el icono del menú.

2. **Instalación del Módulo**:
   - Copia la carpeta `odoom` en tu directorio de `addons`.
   - Actualiza la lista de aplicaciones en Odoo.
   - Instala el módulo `Odoom 2`.

3. **Uso**:
   - Aparecerá un nuevo icono de "Doom 2" en el menú principal.
   - Haz clic en "Jugar Ahora".
   - Pulsa el botón rojo de **[ CLICK PARA EJECUTAR ]** para iniciar el motor.

## ⚙️ Detalles Técnicos
- **Frontend**: OWL (Odoo Web Library) para el componente de acción.
- **Backend**: Controller de Odoo para servir la página standalone.
- **Emulación**: JS-DOS v7+.
- **Seguridad**: Se utiliza una cabecera `Content-Security-Policy` específica para permitir `unsafe-eval` únicamente en la ruta del juego, permitiendo que el motor DOSBox funcione correctamente.

## ⚠️ Nota Legal
Este módulo es un contenedor técnico. Asegúrate de poseer los derechos de uso de los archivos `.wad` o `.jsdos` que incluyas en la carpeta de ROMs.

---
**Desarrollado para Odoo 17**