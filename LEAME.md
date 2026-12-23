# Gardo — versión independiente

*Guárdalo todo. Encuéntralo todo.*

Aplicación web instalable (Android, iPhone, iPad, tabletas, computadoras).
Le permite **saber en todo momento dónde están sus equipos y su material**: cada ficha indica su ubicación (casa, garaje, habitación, estante…), fácil de actualizar cuando mueve algo.
También guarda **la fecha de fin de la garantía y el proveedor de servicio**: ve si el equipo sigue cubierto, con la empresa, teléfono, dirección, persona de contacto y número de contrato. Cuando algo se avería, sabe enseguida a quién llamar.
Y para la seguridad, Gardo ofrece **el cifrado con su propia contraseña**: sus fichas y fotos se cifran en el dispositivo antes de enviarse y se vuelven ilegibles en Drive, incluso para Google (vea *Cifrado* más abajo).
Cada persona inicia sesión con **su cuenta de Google**: sus fichas y fotos se guardan en **su propio Google Drive**, en una carpeta llamada «Gardo». Sin servidor que pagar y sin IA.

Contenido de la carpeta:

| Archivo | Función |
|---|---|
| `index.html` | La aplicación |
| `videos/` | Videos de presentación (francés, inglés, español), que el instalador abre después de elegir el idioma |
| `config.js` | **El único archivo que hay que modificar**: su identificador de Google (paso 2) |
| `confidentialite.html` | Política de privacidad (a completar: nombre, correo, fecha) |
| `simulation/` | Simulación paso a paso de la instalación (3 idiomas) |
| `guide.html` | Esta guía, en francés, inglés y español (se abre desde los ajustes de la aplicación) |
| `manifest.webmanifest`, `sw.js`, `icons/` | Hacen que la aplicación se pueda instalar y usar sin conexión |

---

> **Véalo antes de instalar**: abra `simulation/index.html` (o, en la aplicación, engranaje → *Ver la simulación de instalación*). Muestra toda la instalación paso a paso, en francés, inglés y español.


## Cifrado (opcional)

En el engranaje ⚙ → **Cifrado** → *Activar el cifrado*, cada persona puede proteger su inventario con **su propia contraseña** (8 caracteres o más).

- Las fichas y las fotos se cifran **en el dispositivo** antes de enviarse (AES-256). En Google Drive no se pueden leer, ni siquiera Google. Las versiones antiguas sin cifrar se borran de Drive.
- Los otros dispositivos piden la contraseña una vez (casilla «Recordar la contraseña en este dispositivo»).
- *Cambiar la contraseña* y *Desactivar el cifrado* piden la contraseña actual.
- **Importante: si se olvida la contraseña, nadie puede recuperar los datos**, ni siquiera el creador de la aplicación. La aplicación lo advierte antes de activarlo.
- Disponible con Google Drive (no en el modo «solo en este dispositivo»).

## Paso 1 — Publicar la aplicación en línea (gratis, 5 minutos)

La aplicación debe estar en una dirección **https**. Lo más sencillo: **Netlify**.

1. En una computadora, descomprima el archivo zip.
2. Cree una cuenta gratuita en **netlify.com** (sin cuenta, un sitio depositado se borra al cabo de una hora).
3. Vaya a **app.netlify.com/drop** y arrastre la carpeta `inventaire` a la zona indicada.
4. Netlify le da una dirección como `https://nombre-al-azar.netlify.app`.
   En *Project configuration → Change project name*, elija un nombre, por ejemplo `https://mi-inventario.netlify.app`.
5. **Anote esta dirección**: la necesitará en el paso 2.

> Para actualizar la aplicación más tarde: en Netlify, abra el proyecto, pestaña *Deploys*, y arrastre la carpeta modificada.

## Paso 2 — Crear el identificador de Google (gratis, 15 minutos)

Este identificador permite que la aplicación pida acceso al Google Drive de cada usuario.

1. Vaya a **console.cloud.google.com** e inicie sesión con su cuenta de Google.
2. Arriba, **cree un proyecto** llamado «Inventario».
3. Menú ☰ → **APIs y servicios → Biblioteca** → busque **Google Drive API** → **Habilitar**.
4. Menú ☰ → **Google Auth Platform** (o *APIs y servicios → Pantalla de consentimiento de OAuth*) → **Comenzar**:
   - **Nombre de la aplicación**: «Gardo» (no use «Google» ni «Drive» en el nombre).
   - **Correo de asistencia**: su correo.
   - **Público**: **Externo**.
   - **Información de contacto**: su correo. Acepte las condiciones y luego **Crear**.
5. **Desarrollo de la marca** (Branding): añada
   - Página principal: `https://mi-inventario.netlify.app`
   - Política de privacidad: `https://mi-inventario.netlify.app/confidentialite.html`
6. **Acceso a los datos** → **Agregar o quitar permisos**, marque:
   - `.../auth/drive.file` (Ver, editar, crear y borrar solo los archivos de Google Drive que use con esta aplicación)
   - `openid` y `.../auth/userinfo.email`
   Guarde.
7. **Clientes** → **Crear cliente**:
   - Tipo de aplicación: **Aplicación web**
   - Nombre: «Inventario web»
   - **Orígenes autorizados de JavaScript** → Agregar: `https://mi-inventario.netlify.app` (exactamente su dirección, sin `/` al final)
   - **Crear**. Copie el **ID de cliente** (termina en `.apps.googleusercontent.com`).
8. Abra `config.js` con un editor de texto (Bloc de notas, TextEdit) y reemplace `VOTRE_ID_CLIENT.apps.googleusercontent.com` por su ID de cliente. Guarde.
9. Vuelva a arrastrar la carpeta a Netlify (vea la nota del paso 1).

## Paso 3 — ¿Quién puede iniciar sesión?

Al principio, la aplicación está en modo **Prueba**: solo pueden iniciar sesión las cuentas que usted añada.

- **Para usted y algunas personas**: Google Auth Platform → **Público** → **Usuarios de prueba** → añada las direcciones de Gmail (hasta 100).
- **Para todo el mundo**: Público → **Publicar la aplicación**. Como la aplicación solo usa permisos «no sensibles» (`drive.file`, correo), Google solo pide una verificación básica. Mientras no esté verificada, Google puede mostrar un aviso de «aplicación no verificada»; los usuarios pueden continuar con *Configuración avanzada → Ir a…*. Para quitar el aviso, solicite la verificación en el *Centro de verificación*.

> Consejo: para la verificación, Google prefiere un dominio propio (por ejemplo `mi-inventario.com`, unos 15–25 $ al año) en lugar de una dirección `netlify.app`. Netlify permite conectar su propio dominio.

## Paso 4 — Instalar en los dispositivos

En un **teléfono o tableta**, aparece **automáticamente** una franja «Instalar la aplicación» la primera vez que se abre: en Android, toque **Instalar**; en iPhone y iPad, muestra los dos toques que hay que hacer (Compartir → *Agregar a pantalla de inicio*). «Más tarde» la oculta durante 7 días. Si no:

En el teléfono, la tableta o la computadora abierta sin instalador, la presentación de la primera apertura muestra el **video de presentación** justo después de elegir el idioma (una sola vez; para volver a verlo: engranaje → *Video de presentación*). Si el instalador ya lo mostró, no se repite.


- **Android (teléfono o tableta)**: abra la dirección en **Chrome** → menú ⋮ → **Instalar aplicación** (o *Añadir a la pantalla de inicio*). El engranaje de la aplicación también ofrece «Instalar la aplicación en este dispositivo».
- **iPhone / iPad**: abra la dirección en **Safari** → botón Compartir → **Agregar a la pantalla de inicio**.
- **Computadora**: Chrome o Edge → icono de instalación en la barra de direcciones.

Cada vez que la abra, toque **«Continuar como …»**: Google confirma la cuenta en un segundo (la sesión de Google dura aproximadamente una hora; si caduca, la franja de arriba se vuelve roja: tóquela para volver a conectarse, no se pierde nada).

## Acceso directo en el escritorio (computadora)

Los archivos de instalación piden primero el **idioma** (1 = Français, 2 = English, 3 = Español). Enseguida se abre el **video de presentación** de Gardo en ese idioma (carpeta `videos`, o desde la dirección de la aplicación si el archivo se descargó solo). Luego el acceso directo abre la aplicación en ese idioma. La **primera vez** que se abre, aparece una presentación del producto: elección del idioma y del país, ventajas de Google Drive (foto tomada con el teléfono, detalles completados en la computadora, copia de seguridad), la opción de quedarse en local y un recorrido por las funciones. Puede volver a verse en cualquier momento: engranaje → *Presentación de la aplicación*.

**Lo más sencillo para sus usuarios**: en la aplicación, abra el engranaje → **Crear un acceso directo en el escritorio**.
- **Windows**: se descarga un archivo `Installer-Gardo.cmd` con la dirección de la aplicación ya incluida. Haga doble clic: el acceso directo «Gardo» (con el icono) aparece en el escritorio y en el menú Inicio. Si Windows muestra «Windows protegió su PC», haga clic en *Más información → Ejecutar de todas formas*.
- **Mac**: la aplicación explica cómo hacerlo con Safari (*Archivo → Añadir al Dock*) o Chrome.

**Archivos de instalación incluidos** (carpeta `installation/`, para distribuirlos usted mismo si lo prefiere):

| Archivo | Función |
|---|---|
| `adresse.txt` | Escriba aquí la dirección de su aplicación (paso 1), por ejemplo `https://mi-inventario.netlify.app` |
| `Installer-Windows.cmd` | Crea el acceso directo en el escritorio y en el menú Inicio (Chrome o Edge, en su propia ventana) |
| `Desinstaller-Windows.cmd` | Elimina los accesos directos (los datos no se tocan) |
| `Installer-Mac.command` | Crea «Gardo.app» en el escritorio del Mac (la primera vez: clic derecho → *Abrir*) |

Los archivos de instalación deben quedarse en la misma carpeta que `adresse.txt` y los iconos. Si no encuentran la dirección, la piden.

## Cómo se guardan los datos en Google Drive

```
Mi unidad
└── Gardo
    ├── inventaire.json      ← todas las fichas, categorías, ubicaciones, ajustes
    └── Photos
        ├── photo-2026-….jpg  ← fotos de equipos, facturas, etiquetas
        └── …
```

- La aplicación **solo** ve estos archivos (permiso `drive.file`).
- La misma cuenta en varios dispositivos ve el mismo inventario. Si dos dispositivos guardan a la vez, los cambios se combinan (gana el cambio más reciente de cada ficha).
- Se guarda una copia en el dispositivo: el inventario se ve incluso sin red, y los cambios se envían cuando vuelve la conexión. Las **fotos nuevas** necesitan conexión.
- **Modo dispositivo** («Usar solo en este dispositivo»): todo se queda en la aplicación, en el dispositivo, fotos incluidas, sin cuenta de Google. La elección se recuerda. Para respaldar más tarde, abra el engranaje → **Conectarse a Google Drive**: las fichas y las fotos se transfieren automáticamente.
  ⚠️ En modo dispositivo, si desinstala la aplicación o borra los datos del navegador, el inventario se pierde. Exporte a Excel con regularidad, o pase a Google Drive.

## Publicar en Google Play (opcional)

1. Con la aplicación en línea, vaya a **pwabuilder.com**, escriba su dirección y luego **Package for stores → Android**. Obtiene un paquete listo para Google Play.
2. Cuenta de desarrollador de Google Play: 25 $ US, un solo pago.
3. En Google Cloud, añada la dirección y las huellas que pida PWABuilder si es necesario (la guía de PWABuilder las indica).

La App Store de Apple exige una suscripción de 99 $ US al año y una Mac; en iPhone, la instalación desde Safari (paso 4) funciona sin ella.

## Si hay un problema

| Mensaje | Solución |
|---|---|
| «La aplicación aún no está configurada» | El ID de cliente no está en `config.js`, o la carpeta no se volvió a depositar en Netlify. |
| Error de Google `origin_mismatch` | La dirección en *Orígenes autorizados de JavaScript* no coincide exactamente con la del sitio. |
| Error de Google `access_denied` / «acceso bloqueado» | La cuenta no está entre los usuarios de prueba, o la aplicación no está publicada. |
| La ventana de Google no se abre | Permita las ventanas emergentes para el sitio. |
| La cámara abre los archivos | Vea «Ayuda: tomar fotos en una tableta» en la aplicación (permiso Cámara de Chrome). |
