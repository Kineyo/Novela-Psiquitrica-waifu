# Expediente Carmesi.

<p align="center">
  <img src="assets/Banner.jpeg" width="100%" alt="Expediente Carmesi." />
  </br>
</p>

Novela visual desarrollada en **Ren'Py**.

## Sinopsis y visión futura

Este proyecto es un **fangame de *Devil May Cry*** ambientado en un **hospital psiquiátrico**, donde la línea entre la realidad demoníaca, el trauma y el delirio se vuelve cada vez más difusa. Bajo una mezcla de tensión psicológica, drama y humor absurdo característico de la saga, la historia reimagina a sus personajes icónicos como pacientes, personal médico o manifestaciones dentro de los pasillos de la institución.

A lo largo de la aventura, el jugador deberá explorar distintas áreas del hospital, interactuar con sus residentes y tomar decisiones clave que alterarán tanto las relaciones entre los personajes como su propia percepción de lo que ocurre, desbloqueando múltiples rutas y finales alternativos.

### Metas a futuro
- **Narrativa ramificada:** Historia completa con múltiples capítulos, rutas por personaje y varios finales según tus elecciones.
- **Apartado visual:** *Sprites* expresivos, ilustraciones clave (*CGs*), fondos propios del hospital y una interfaz personalizada de estética clínica y gótica.
- **Audio y ambientación:** Música, efectos de sonido y transiciones acordes al tono de *Devil May Cry*.

Actualmente, el repositorio cuenta con un prototipo inicial funcional en `game/script.rpy` pensado para probar la estructura de diálogos, transiciones, posicionamiento de *sprites* y ramificación de finales.

> *Nota: Este es un proyecto hecho por fans sin fines de lucro. *Devil May Cry* y sus personajes pertenecen a Capcom.*

---


## Arquitectura del proyecto

<img src="assets/banner.gif" width="50%" alt="Dante menu" />

El proyecto sigue la estructura estándar de **Ren'Py**:

```text
.
├── .github/
│   └── pull_request_template.md  # Plantilla para Pull Requests
├── assets/
│   └── Dante.jpg                 # Imagen de portada para el README
├── game/
│   ├── script.rpy                # Guion principal, personajes, escenas y finales
│   ├── options.rpy               # Configuración general (nombre, versión, audio, build)
│   ├── screens.rpy               # Definición de pantallas y menús de la interfaz
│   ├── gui.rpy                   # Configuración visual y estilos de la GUI
│   ├── gui/                      # Recursos gráficos de la interfaz (botones, marcos, etc.)
│   ├── images/                   # Fondos y sprites de personajes
│   ├── audio/                    # Música, efectos de sonido y voces
│   ├── libs/                     # Librerías o dependencias adicionales
│   ├── tl/                       # Archivos de traducción
│   ├── saves/                    # Partidas guardadas y datos persistentes locales
│   └── cache/                    # Caché y bytecode compilado por Ren'Py
├── LICENSE                       # Licencia GNU GPLv3 (código fuente)
├── LICENSE-ASSETS.md             # Límites de uso de personajes (CAPCOM) y recursos
└── README.md                     # Documentación principal
```

### Flujo básico
1. `game/options.rpy` define los metadatos del juego (`config.name`, `build.name`, `config.version`) y las transiciones globales.
2. `game/gui.rpy` y `game/screens.rpy` controlan cómo se muestran los cuadros de diálogo, menús y pantallas.
3. `game/script.rpy` es el punto de entrada de la narrativa (`label start`), donde se declaran los personajes, se cargan las imágenes de `game/images/` y se ramifica la historia mediante `menu` y `jump`.

---

## Tutorial: cómo reproducir y compilar con Ren'Py

### Requisitos
- Tener instalado **Ren'Py SDK** (el proyecto se ha ejecutado con **Ren'Py 8.6.2**). Puedes descargarlo desde [renpy.org](https://www.renpy.org/latest.html).

### 1. Cargar el proyecto en Ren'Py
1. Clona o descarga este repositorio en tu equipo.
2. Abre el **Ren'Py Launcher**.
3. Ve a **Preferencias** (*Preferences*) → **Carpeta de proyectos** (*Projects Directory*) y selecciona la carpeta padre donde guardaste este repositorio.
4. De regreso en la pantalla principal del Launcher, selecciona el proyecto en la lista de la izquierda.

### 2. Reproducir (probar) el juego
- **Desde el Launcher:** Con el proyecto seleccionado, haz clic en **Iniciar proyecto** (*Launch Project*).
- **Desde la terminal (opcional):** Si tienes el SDK descargado, puedes ejecutar:
  ```bash
  /ruta/al/renpy-sdk/renpy.sh .
  ```

### 3. Compilar para distribución
1. En el **Ren'Py Launcher**, selecciona el proyecto y haz clic en **Generar distribuciones** (*Build Distributions*).
2. Marca los paquetes de destino que quieras generar (por ejemplo: *PC: Windows y Linux*, *Linux*, *Mac*, etc.).
3. Haz clic en **Generar** (*Build*).
4. Ren'Py compilará los scripts (`.rpyc`) y empaquetará los archivos en una carpeta `<build.name>-<version>-dists` junto al directorio del proyecto, lista para compartir o ejecutar sin necesidad del SDK.

---

## Contribuir

Si deseas colaborar con escenas, arte, correcciones o mejoras de interfaz:

1. Abre un **Issue** en GitHub o selecciona uno de los que estén disponibles y comenta que lo vas a tomar.
2. Haz un **fork** del repositorio, configura este repositorio como `upstream` y tu fork como `origin`.
3. Crea tu rama, realiza tus cambios y haz `commit` de tus aportes.
4. Sube tu rama y abre un **Pull Request** siguiendo la plantilla en [`.github/pull_request_template.md`](.github/pull_request_template.md).

## Licencia

Este proyecto separa el licenciamiento del **código fuente** y el de los **personajes/recursos**:

- **Código fuente:** Los scripts propios de Ren'Py (`*.rpy`) se distribuyen bajo la licencia **GNU General Public License v3.0 (GPL-3.0)**, disponible en [LICENSE](LICENSE).
- **Personajes de *Devil May Cry* y recursos:** Los límites de uso, la exclusión comercial y la reserva de derechos sobre personajes como **Dante** (propiedad de **CAPCOM Co., Ltd.**) están declarados en [LICENSE-ASSETS.md](LICENSE-ASSETS.md).

> *Proyecto hecho por fans, sin fines de lucro. Todos los derechos sobre Dante y *Devil May Cry* pertenecen a CAPCOM Co., Ltd.*
