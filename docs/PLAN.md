# Plan del proyecto

## Objetivo

Arrancar FFXIV en el PC y jugarlo desde otros dispositivos con una experiencia cómoda y personalizada. El uso principal es en casa para tareas básicas: misiones, crafting, mercado, retainers y gestión. El contenido exigente (raids) no es prioritario, así que se acepta un retraso moderado. También se quiere conectar desde fuera de casa de forma ocasional con el móvil.

## Decisiones tomadas

| Tema | Decisión | Motivo |
|---|---|---|
| Servidor de streaming | **Apollo** (variante de Sunshine) | Pantalla virtual a la resolución de cada dispositivo y NVENC. Es compatible con Windows 10 22H2. |
| Cliente para móvil y Fire TV | **Fork de Moonlight-Android/Artemis** | Fire TV es Android, así que una sola app sirve para los dos. Con el fork controlamos toda la interfaz encima del vídeo. |
| Cliente para Steam Deck | **Moonlight (Flatpak) y un perfil de Steam Input** | La Deck ya tiene controles físicos. Solo haremos un fork si se queda corto. |
| Acceso desde fuera | **Tailscale** | Gratis, sin abrir puertos y cifrado. |
| Encendido del PC | **Enchufe de domótica y la opción «Restore on AC power loss» de la BIOS** | Ya está configurado. |
| Licencia | **GPL-3.0** | Es obligatoria al derivar de Moonlight. El repo ya es público. |

**Por qué no lo hacemos desde cero:** la captura, la codificación por hardware, la red con poco retraso y la decodificación ya están resueltas y muy probadas. La personalización que se nota está en la capa de controles, que es la que construimos nosotros.

## Fases

| Fase | Qué | Estado |
|---|---|---|
| 0 | Instalar Apollo y Tailscale y probar con las apps normales en el móvil, la Fire TV y la Deck. Medir el retraso y la calidad. | **En curso**: ver [FASE-0.md](FASE-0.md) |
| 1 | App Android (móvil): mando virtual editable, botones de habilidades, modos táctiles, barra de texto y perfiles | Diseño iniciado: ver [FASE-1-DISENO.md](FASE-1-DISENO.md) |
| 2 | Adaptar la app a Fire TV: navegación con el mando de la tele y mando Bluetooth | Pendiente |
| 3 | Perfil de Steam Input para la Deck y, si hace falta, un cliente propio | Pendiente |
| 4 | Extras: arrancar o cerrar el juego, apagar el PC e integración con domótica | Pendiente |

## Información del entorno

- PC: Windows 10 22H2, GPU NVIDIA, conectado por cable (Cat 8) al router con 1 Gbps.
- Wifi 6 en casa con Deco (malla).
- Móvil Android, Fire TV (modelo por confirmar) y Steam Deck.
- Nadie usa el PC mientras se juega desde otro dispositivo, y no importa que la pantalla del PC muestre el juego.

## Pendiente de confirmar

- [ ] Modelo de Fire TV y si hay mando Bluetooth para jugar en la tele.
- [ ] Cómo se lanza el juego (Steam, launcher oficial o XIVLauncher) y si se usa OTP.
- [ ] Qué plugins se quieren manejar desde el móvil.
- [ ] Opcional y recomendado: pasar a Windows 11, porque Windows 10 ya no recibe parches de seguridad.

## Normas del juego

Se respeta lo siguiente:

- No se modifica el cliente del juego, no se lee su memoria y no se inyecta código.
- Cada pulsación del usuario produce una sola acción: no hay macros automáticas ni bots.
- Solo se transmite la imagen y se envía la entrada, igual que Steam Remote Play o un escritorio remoto.
