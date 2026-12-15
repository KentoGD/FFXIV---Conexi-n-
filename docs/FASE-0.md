# Fase 0: preparar el PC y probar con las apps normales

**Objetivo:** antes de programar nada, comprobar que el streaming funciona bien en tu PC, tu red y tus tres dispositivos. Usaremos las apps existentes (Apollo, Artemis y Moonlight). Lo que midamos aquí servirá para saber qué ajustes usar en nuestra app.

**Tiempo estimado:** una tarde.

> Si algún menú no se llama exactamente como pone aquí (cambian con las versiones), busca el más parecido y apúntalo. Lo corregimos en esta guía.

---

## Paso 1: preparar el PC

### 1.1 Actualizar el driver de NVIDIA
1. Abre **GeForce Experience** o la **app de NVIDIA**. Si no la tienes, entra en nvidia.com/drivers.
2. Instala el último driver **Game Ready**.
3. Reinicia.

### 1.2 Ajustes de FFXIV
Dentro del juego, ve a **Sistema → Configuración del sistema**:
- **Pantalla → Modo de pantalla: «Ventana sin bordes»**. Es importante, porque así el juego se adapta solo cuando la resolución cambia según el dispositivo. En pantalla completa exclusiva suele dar problemas.
- **Pantalla → Resolución:** la del escritorio. La ventana sin bordes la usa automáticamente.
- **Otros → Mando:** activa **«Habilitar mando»** si no lo está. Lo usaremos en la Deck, en la Fire TV y en el mando virtual del móvil.

En **Configuración de personaje → Mando** elige el tipo de mando **Xbox**. El streaming simula un mando Xbox, así que los botones aparecerán con esos iconos.

### 1.3 Que Windows inicie sesión solo (opcional, pero recomendado para tu caso)
Como el PC se enciende con el enchufe de domótica, conviene que entre en tu usuario sin pedir contraseña. Así el juego se puede abrir sin tocar el PC.
1. Pulsa **Windows + R**, escribe `netplwiz` y pulsa **Intro**.
2. Desmarca **«Los usuarios deben escribir su nombre y contraseña para usar el equipo»**.
3. Pulsa **Aceptar** y escribe tu contraseña dos veces.

> Si no ves esa casilla: ve a **Configuración → Cuentas → Opciones de inicio de sesión** y desactiva **«Para mayor seguridad, habilita el inicio de sesión de Windows Hello…»**. Luego repite el proceso.
>
> Contrapartida: cualquiera que tenga acceso físico al PC entra sin contraseña. En casa suele ser aceptable.

### 1.4 Evitar que el PC se duerma
**Configuración → Sistema → Inicio/apagado y suspensión → Suspensión: «Nunca»** (al menos cuando está enchufado). La pantalla sí se puede apagar.

---

## Paso 2: instalar Apollo (el servidor de streaming)

1. Ve a **github.com/ClassicOldSong/Apollo/releases**.
2. Descarga el instalador `.exe` de la última versión estable (sin «alpha» ni «beta»).
3. Instálalo con las opciones por defecto. Instala también:
   - **SudoVDA**, el controlador de la pantalla virtual,
   - **ViGEmBus**, el controlador del mando virtual. Si el instalador lo pregunta, di que sí.
4. Reinicia el PC.

> Si tienes instalado **Sunshine**, **Parsec**, **Virtual Display Driver** u otro programa de pantallas virtuales, **desinstálalo antes**. El autor de Apollo avisa de que se pelean entre ellos.

### 2.1 Primera configuración
1. Abre el navegador en el PC y entra en **https://localhost:47990**.
2. El navegador avisará de que el certificado no es seguro. Es normal, porque es tu propio PC: pulsa **Avanzado → Continuar**.
3. Crea un **usuario y contraseña** para el panel de Apollo y apúntalos.
4. Ve a **Configuration → Audio/Video** y comprueba que el encoder es **NVENC** (NVIDIA). Si pone «Autodetect», vale.
5. Deja el resto por defecto de momento.

### 2.2 Añadir FFXIV como aplicación
En **Applications → Add New**:
- **Application Name:** `FFXIV`
- **Command:** la ruta del launcher que uses (dímela y la ajustamos). Ejemplos:
  - Steam: `steam://rungameid/39210`
  - Launcher oficial: `"C:\Program Files (x86)\SquareEnix\FINAL FANTASY XIV - A Realm Reborn\boot\ffxivboot.exe"`
  - XIVLauncher: `"%LOCALAPPDATA%\XIVLauncher\XIVLauncher.exe"`
- Guarda.

La aplicación **«Desktop»**, que viene por defecto, también te sirve para entrar al escritorio y abrir el juego a mano.

### 2.3 Permisos de los dispositivos (importante)
Apollo da **todos los permisos solo al primer dispositivo que emparejes**. Los siguientes solo pueden «ver». Por eso, **empareja primero el móvil**. Para el resto (Fire TV y Deck), entra después en **Clients** en el panel de Apollo y dales permisos de:
- **Launch Apps** (abrir aplicaciones),
- **Mouse Input**, **Keyboard Input** y **Controller Input** (ratón, teclado y mando),
- **Clipboard**, si aparece (sirve para pegar texto).

Si al conectar algo no responde (no se mueve el ratón, no funciona el mando, sale «Permission Denied»), casi siempre es por esto.

---

## Paso 3: el móvil Android, con Artemis

**Artemis** es el cliente Android hecho para Apollo: la pantalla virtual se adapta sola al móvil y tiene sincronización de portapapeles. Es la base que usaremos para nuestra app.

1. En el móvil, entra en **github.com/ClassicOldSong/moonlight-android/releases** y descarga el `.apk` de la última versión.
2. Ábrelo. Android pedirá permiso para **instalar apps de origen desconocido** para el navegador: acéptalo.
3. Abre Artemis con el móvil **conectado a la wifi de casa**. Tu PC debería aparecer solo.
4. Tócalo. Aparecerá un **PIN de 4 cifras**.
5. En el PC, en el panel de Apollo, ve a **PIN**, escribe ese PIN y un nombre (por ejemplo `Movil`) y pulsa **Send**.
6. Ya está emparejado. Toca **FFXIV** o **Desktop**.

### Ajustes recomendados en Artemis (rueda dentada)
| Ajuste | Valor inicial |
|---|---|
| Resolución | La nativa del móvil, o 1080p si va justo |
| FPS | 60 |
| Bitrate | 20–30 Mbps en casa |
| Codec | HEVC (H.265) |
| Mostrar estadísticas | **Activado** (para las mediciones) |

Prueba los dos modos de ratón que trae (trackpad y toque directo) y anota cuál te gusta más y qué echas de menos.

---

## Paso 4: la Fire TV

1. En la Fire TV, abre la **Appstore**, busca **Moonlight** e instálalo.
2. Ábrelo con la Fire TV en la misma red. Empareja igual que el móvil (PIN en el panel de Apollo, con el nombre `FireTV`).
3. **Dale permisos en Apollo → Clients** (ver el apartado 2.3).
4. Para jugar necesitas un **mando Bluetooth**, porque el mando de la tele no basta. En la Fire TV: **Configuración → Mandos y dispositivos Bluetooth → Mandos de juegos**.

> Más adelante también se puede instalar Artemis en la Fire TV (con la app «Downloader»), igual que nuestra app. Para esta primera prueba vale con Moonlight.

---

## Paso 5: la Steam Deck

1. Pasa al **Modo escritorio** (botón Steam → Apagar → Cambiar a escritorio).
2. Abre **Discover**, busca **Moonlight** e instálalo.
3. En Steam (en modo escritorio): **Juegos → Añadir un juego que no es de Steam → Moonlight**.
4. Vuelve al **Modo juego**. Abre Moonlight desde la biblioteca (pestaña «Juegos que no son de Steam»).
5. Empareja (PIN en Apollo, con el nombre `SteamDeck`) y **dale permisos en Apollo → Clients**.
6. En los ajustes de Moonlight pon la resolución **1280×800** (la nativa de la Deck), 60 FPS y unos 20 Mbps.

Con el mando de la Deck y FFXIV en modo mando debería funcionar directamente. En la fase 3 haremos un perfil de Steam Input para los trackpads y los botones traseros.

---

## Paso 6: Tailscale, para jugar desde fuera de casa

1. Crea una cuenta en **tailscale.com**. Puedes entrar con Google.
2. Instala **Tailscale en el PC** (Windows) e inicia sesión. En sus opciones, activa **«Run unattended»** para que funcione aunque no hayas iniciado sesión.
3. Instala **Tailscale en el móvil** (Play Store) e inicia sesión **con la misma cuenta**.
4. En la app de Tailscale del móvil verás tu PC con una IP del tipo **100.x.y.z**. Apúntala.
5. Prueba **con los datos móviles** (wifi apagada):
   - Activa Tailscale en el móvil.
   - En Artemis, pulsa **+ (Añadir PC manualmente)** y escribe esa IP 100.x.y.z.
   - Conecta y baja el bitrate a **5–10 Mbps** y la resolución a 720p.

> No hace falta abrir puertos en el router. No uses la opción de abrir puertos o UPnP del router para esto.

---

## Paso 7: mediciones (rellena esta tabla)

Con las estadísticas activadas, se ven la latencia y los fotogramas perdidos. Haz en cada dispositivo unos 10 minutos de algo típico: andar por una ciudad, abrir menús, crafting o una misión.

| Dispositivo | Red | Resolución / FPS / Mbps | Latencia total (ms) | ¿Cortes o tirones? | Sensación (1–5) | Notas |
|---|---|---|---|---|---|---|
| Móvil | Wifi casa | | | | | |
| Móvil | Datos + Tailscale | | | | | |
| Fire TV | Wifi casa | | | | | |
| Steam Deck | Wifi casa | | | | | |

**Referencias orientativas:** menos de 40 ms de latencia total se siente muy bien. Entre 40 y 80 ms va bien para lo que quieres hacer (misiones, crafting, menús). Por encima de 100 ms se nota bastante.

**Prueba también:**
- [ ] Que la imagen se ajusta a la pantalla de cada dispositivo, sin bandas negras raras.
- [ ] Escribir en el chat: abre el teclado en Artemis, pulsa Intro en el juego, escribe y pulsa Intro.
- [ ] Copiar texto en el móvil y pegarlo en el chat del juego (Ctrl+V) para probar la sincronización del portapapeles.
- [ ] Usar un comando `/` de un plugin.
- [ ] Encender el PC con el enchufe de domótica y conectar desde el móvil sin tocar el PC.

---

## Qué me tienes que contar al terminar

1. La tabla de mediciones, aunque sea aproximada.
2. Qué te ha molestado o qué echas en falta en cada dispositivo. Esto es lo que más nos importa para la fase 1.
3. Cualquier paso de esta guía que no coincida con lo que viste.
4. Lo pendiente: el modelo de Fire TV, el launcher y si usas OTP, y los plugins.

## Problemas típicos

| Problema | Solución |
|---|---|
| El PC no aparece en la app | Comprueba que estáis en la misma red. Añádelo a mano con la IP local del PC (`ipconfig` en el PC, «Dirección IPv4»). Revisa que el firewall de Windows permite Apollo. |
| Pantalla negra al conectar | Comprueba que no hay otro programa de pantalla virtual. Reinicia el servicio Apollo o el PC. |
| No se mueve el ratón o no va el mando | Faltan permisos del dispositivo en **Apollo → Clients**. |
| Tirones en la wifi | Baja el bitrate. Comprueba que el dispositivo está en 5 GHz o wifi 6 y cerca de un Deco. |
| El juego aparece en otra resolución | Pon FFXIV en **ventana sin bordes**. |
