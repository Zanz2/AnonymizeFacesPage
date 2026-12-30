[English](../privacy_policy) | [Deutsch](../de/privacy_policy) | **Español** | [Français](../fr/privacy_policy) | [中文](../zh/privacy_policy) | [한국어](../ko/privacy_policy) | [日本語](../ja/privacy_policy)

# Política de privacidad de Anonymize Faces

**Fecha de entrada en vigor: 19 de agosto de 2026**

## Introducción

Te damos la bienvenida a la página de la política de privacidad de Anonymize Faces. Respetamos tu privacidad y nos comprometemos a protegerla. Esta Política de privacidad explica cómo tratamos tu información cuando usas nuestra aplicación.

## Resumen

**Anonymize Faces no recopila, almacena ni transmite ningún dato personal.** Toda la detección de caras y personas y todo el proceso de anonimización se realizan localmente en tu dispositivo. Esta app nunca sube tus fotos ni tus videos, ni originales ni anonimizados, a ningún sitio.

## Información que no recopilamos

La privacidad es la razón de ser de nuestra app. No recopilamos:

- Identificadores personales (nombre, dirección de correo electrónico, número de teléfono, etc.)
- Las fotos o los videos que procesas: nunca salen de tu dispositivo a través de esta app
- Datos de ubicación
- Información del dispositivo
- Estadísticas de uso ni informes de fallos
- Historial de navegación
- Cookies ni datos de seguimiento
- Ninguna otra información personal

## Cómo funciona la app

- Eliges las fotos o el video con el selector estándar del sistema de Apple. La app solo ve lo que seleccionas expresamente; por el mero hecho de instalarla, nunca obtiene acceso a toda tu fototeca.
- La detección de caras y personas (con Vision, la tecnología de Apple que funciona en el dispositivo) y la anonimización (procesamiento de imágenes en el dispositivo, incluida la IA en el dispositivo para la función opcional “Cara realista”) se ejecutan localmente y por completo en tu dispositivo.
- Los resultados anonimizados se guardan en un álbum aparte de tu fototeca, llamado “Anonymized”. Tus fotos y videos originales nunca se modifican.
- Nada de esto (ni tus originales, ni tus resultados anonimizados, ni ningún paso intermedio) se transmite nunca, ni a nosotros ni a terceros.

## Datos faciales

Anonymize Faces existe precisamente para detectar y ocultar caras, así que esta sección explica ese
proceso con todo detalle, aparte del resumen general anterior.

**Qué datos faciales se crean.** Cuando eliges una foto o un video, Vision, la tecnología de Apple que funciona en el dispositivo,
lo analiza para localizar las caras (`VNDetectFaceRectanglesRequest` y, según el estilo de ocultación
que elijas, `VNDetectFaceLandmarksRequest`). Esto genera únicamente datos geométricos: las coordenadas
en píxeles de un recuadro alrededor de cada cara y, en algunos estilos de ocultación, un pequeño número
de puntos de referencia faciales (como la posición de los ojos o el contorno de la cara) que se usan
solo para dar la forma correcta a la ocultación. La app no crea ninguna representación vectorial de la cara (embedding), ninguna
plantilla biométrica ni ninguna otra representación pensada para identificar o volver a identificar a
una persona, y estos datos no pueden utilizarse para determinar a quién pertenece una cara.

**Cómo se usan.** Estos datos geométricos se usan únicamente para indicar a la app dónde aplicar un
desenfoque, un pixelado, un bloque sólido o un reemplazo generado con IA sobre cada cara detectada.
Nunca se usan para reconocimiento facial, verificación de identidad, autenticación, publicidad,
elaboración de perfiles ni ningún otro fin que no sea producir la foto o el video anonimizado que has
solicitado.

**Almacenamiento y conservación.** Estos datos faciales existen solo en la memoria mientras se procesa
una foto o un video, y se descartan en cuanto termina el procesamiento de ese elemento; como muy tarde,
al cerrar la app. Nunca se escriben en el disco por sí mismos. Lo único que se guarda en el disco es:
(1) el resultado anonimizado que decides guardar, que por diseño ya no contiene los píxeles originales
e identificables de la cara en las zonas detectadas y ocultadas, y (2) en el caso de los suscriptores
de Pro que usan la función opcional Historial de la app, una miniatura reducida de ese mismo resultado
ya anonimizado (nunca de la cara original), que se guarda localmente en el dispositivo y que puedes
eliminar en cualquier momento desde la app.

**Comunicación a terceros.** Los datos faciales nunca se comparten con terceros ni se transmiten a ningún sitio,
tampoco a nosotros. La detección y el procesamiento se realizan por completo en el dispositivo; la app
no hace ninguna llamada de red que pueda enviar fuera del dispositivo fotos, videos, zonas de caras
detectadas ni ningún dato derivado de ellos.

**Lugar de almacenamiento.** En ningún lugar fuera del dispositivo. Todos los datos faciales existen
solo en la memoria de tu dispositivo durante el procesamiento, en un hardware que controlas tú, durante
el tiempo necesario para producir tu resultado anonimizado.

**Eliminación.** Como los datos faciales nunca se conservan más allá de la operación concreta que los
creó, no hay nada cuya eliminación tengas que solicitar aparte: dejan de existir por sí solos cuando
termina el procesamiento de esa foto o ese video. Los resultados anonimizados guardados en tu fototeca
y las miniaturas del Historial (que nunca contienen los datos faciales originales detectados, solo el
resultado ya ocultado) los puedes eliminar en cualquier momento desde la app Fotos o desde la pantalla
Historial de la app.

## Metadatos de fotos y videos

De forma predeterminada, Anonymize Faces elimina de las copias anonimizadas la ubicación, la fecha y hora y los metadatos del dispositivo antes de guardarlas. Los suscriptores de Pro pueden optar por escribir una ubicación personalizada, una fecha personalizada o ambas en un archivo anonimizado en lugar de eliminar esos datos; son valores que eliges tú y que la app escribe localmente en tu dispositivo. Nunca se nos envían a nosotros ni a nadie más.

## Acceso a la fototeca

La app pide permiso para guardar los resultados anonimizados en un nuevo álbum de Fotos. Este permiso se usa solo para guardar. Para elegir las fotos o el video que quieres anonimizar se usa el selector del propio sistema de Apple, que no requiere ningún permiso sobre el conjunto de la fototeca.

## Historial en la app (Pro)

Los suscriptores de Pro pueden mantener, si lo desean, un registro local de las anonimizaciones anteriores (una pequeña miniatura y datos básicos, no copias completas de tus fotos) para volver a consultarlas más adelante en la app. Este historial se guarda solo en tu dispositivo, nunca se transmite a ningún sitio y se puede borrar en cualquier momento desde la app.

## Suscripciones y pago

Anonymize Faces Pro es una suscripción con renovación automática que Apple factura y gestiona por completo a través del App Store y de tu cuenta de Apple. Nosotros no recibimos, procesamos ni almacenamos tus datos de pago; esa transacción se rige por las prácticas de privacidad de Apple. Consulta la [Política de privacidad de Apple](https://www.apple.com/legal/privacy/) para saber cómo trata Apple las compras en el App Store.

## Servicios de terceros

Nuestra app no integra ningún servicio de análisis, publicidad ni seguimiento de terceros. No usamos herramientas de informes de fallos, porque eso supondría que datos sobre tu dispositivo salieran de él, lo que va en contra del propósito mismo de esta app.

## Seguridad de los datos

Como no recopilamos ni recibimos ninguno de tus datos, no existe riesgo de que se vean comprometidos en un servidor nuestro. Todo lo que la app procesa o almacena está protegido por las funciones de seguridad integradas en tu propio dispositivo.

## Privacidad de los menores

Nuestra aplicación no recopila información personal de los menores de 13 años, porque no recopila información personal de nadie.

## Cambios en esta Política de privacidad

Es posible que actualicemos nuestra Política de privacidad de vez en cuando. Te informaremos de cualquier cambio publicando la nueva Política de privacidad en esta página y actualizando la “Fecha de entrada en vigor” que aparece al principio.

## Tus derechos

Como no recopilamos ningún dato personal, no tenemos información personal tuya a la que puedas acceder o que puedas corregir, actualizar o eliminar. Todo lo que la app procesa o almacena permanece en tu propio dispositivo y bajo tu control en todo momento.

## Contacto

Si tienes alguna pregunta sobre esta Política de privacidad, escríbenos (incluye “(Privacy)” en el asunto):

- Correo electrónico: garazraz@outlook.com

## Aviso sobre los requisitos del App Store

Esta Política de privacidad se proporciona para cumplir los requisitos del App Store de Apple. Aunque no recopilamos ningún dato, Apple exige que todas las apps tengan una política de privacidad.

[← Volver a Ayuda](index.html) | [Términos de uso](terms_of_service)
