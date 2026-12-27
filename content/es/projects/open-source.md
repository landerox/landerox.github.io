---
description: "Software de código abierto de Fernando Landero: ZDX, menús con búsqueda para mantener el sistema y los proyectos en Zsh, y el pipeline que construye este sitio."
hide:
  - toc
icon: material/source-branch
---

# :material-source-branch: Código abierto

> Dos proyectos públicos: una caja de herramientas para la terminal que uso a
> diario y el pipeline que construye este sitio.

## ZDX — Zsh Developer Experience Suite

Uso ZDX para mantener mi sistema y revisar mis proyectos desde la terminal.
Está hecho para Zsh y Oh My Zsh, y abre menús con búsqueda mediante `fzf` que
muestran los detalles de cada acción. Cada comando también se ejecuta
directamente, sin menú.

El recorrido público graba una sesión real: abre el menú System para revisar
la salud del equipo y luego el menú Developer para revisar un proyecto de
Python. Ambos comandos son de solo lectura, y su guía explica cómo reproducir
la grabación.

<!-- markdownlint-disable MD013 -->
[:material-github: Ver ZDX en GitHub](https://github.com/landerox/zdx-suite){ .md-button .md-button--primary target="_blank" }
[:material-console: Ver el recorrido](https://github.com/landerox/zdx-suite/blob/main/docs/demo.md){ .md-button target="_blank" }
<!-- markdownlint-enable MD013 -->

### Tres comandos para empezar

| Comando | Qué hace |
| :--- | :--- |
| `zdx` | Abre el menú principal para elegir una suite |
| `sys-health` | Revisa disco, memoria, swap y servicios fallidos, solo lectura |
| `zdx dev dev-clean-all --dry-run` | Lista lo que borraría una limpieza del proyecto |

### Qué incluye

La versión 0.1.1 tiene dos suites con 51 comandos. Se abren desde `zdx` o
directamente con `sys-menu` y `dev-menu`, y cada una se carga solo la primera
vez que la usas. El
[README del proyecto](https://github.com/landerox/zdx-suite) documenta el
catálogo actual, los requisitos por plataforma y sus límites.

| Suite | Comandos | Ejemplos |
| :--- | :--- | :--- |
| System | 25 | Reportes del equipo, puertos, procesos y servicios, actualización de paquetes y herramientas, limpieza del sistema, configuración de WSL |
| Developer | 26 | Pruebas, cobertura, tipos y linters, análisis de seguridad, actualización de dependencias, hooks y GitHub Actions, limpieza del proyecto |

### Seguro por defecto

* La limpieza y las actualizaciones combinadas muestran su plan, ofrecen una
  ejecución de prueba y piden confirmación. ZDX vuelve a verificar cada
  objetivo de limpieza antes de borrarlo.
* Los controles del proyecto empiezan de inmediato y pueden ejecutar sus
  propios hooks, así que úsalos solo en una copia de confianza.
* El instalador solo enlaza una copia que tú has revisado: no descarga nada
  ni toca tu archivo de arranque del shell.
* Tu configuración y tus funciones en `~/.config/zdx` son código Zsh que se
  ejecuta con tus privilegios. ZDX verifica su propietario y sus permisos
  antes de cargarlas.

**Calidad.** Pruebas BATS en Linux y macOS; `shellcheck`, `gitleaks`,
`actionlint`, `zizmor` y `zsh -n` en pre-commit y CI; releases desde etiquetas
firmadas, con suma SHA-256 y procedencia de compilación. Funciona en Linux,
WSL y macOS con Zsh 5.8.1 o posterior. Licencia MIT.

## Este sitio — landerox.github.io

El [repositorio de este sitio](https://github.com/landerox/landerox.github.io)
es público: el contenido en Markdown, la compilación bilingüe con Zensical y
los controles que debe pasar cada cambio, como Actions fijadas por SHA, CodeQL,
Lighthouse CI y pruebas de navegador.
[`docs/decisions.md`](https://github.com/landerox/landerox.github.io/blob/main/docs/decisions.md)
explica cada elección de herramienta y las alternativas descartadas.

### Premisas UX/UI {#ux-ui}

El sitio también es un pequeño caso de estudio para hacer útiles las ideas
técnicas sin exigir que el visitante conozca antes el vocabulario.

1. **Explicar por niveles.** Cada herramienta abre con un ejemplo resuelto y
   guarda sus fórmulas y límites en un solo desplegable.
2. **Mostrar estado y recuperación.** Failure Lab separa espera, guardados,
   reintentos y rechazos, para no confundir un servicio detenido con trabajo
   perdido.
3. **Sugerir sin ejecutar.** En la CLI, las sugerencias tenues y los ejemplos
   completan la entrada; solo Enter ejecuta un comando.
4. **Mantener un solo lenguaje visual.** Tokens de color comunes, superficies
   discretas y movimiento contenido, comprobados en contraste, foco, zoom y
   pantallas estrechas en ambas paletas.
5. **Conservar control y privacidad.** Las herramientas se ejecutan en local,
   el movimiento puede reducirse y el contenido se lee sin JavaScript.

El formato responde al contenido: celdas de tabla breves y fáciles de recorrer
([tablas de USWDS](https://designsystem.digital.gov/components/table/)),
tarjetas que llevan a una acción y no son solo un borde
([tarjetas de USWDS](https://designsystem.digital.gov/components/card/)) y
desplegables solo para el contexto que algunos visitantes necesitan
([detalles de GOV.UK](https://design-system.service.gov.uk/components/details/)).
[WCAG 2.2](https://github.com/w3c/wcag/tree/WCAG22-20241212) es la referencia
de accesibilidad. Las comprobaciones automáticas y de navegador detectan
defectos; no sustituyen las sesiones con visitantes reales, que el estudio
[Usabilidad de herramientas](labs.md#experience-lab-experience-lab) planifica
y aún no ha realizado. La implementación y sus restricciones están en el
[sistema de diseño](https://github.com/landerox/landerox.github.io/blob/main/docs/design.md).

<!-- markdownlint-disable MD013 -->
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "SoftwareSourceCode",
  "name": "ZDX (Zsh Developer Experience Suite)",
  "description": "Menús interactivos basados en fzf para mantener el sistema y los proyectos desde Zsh, pensados como complemento de Oh My Zsh.",
  "codeRepository": "https://github.com/landerox/zdx-suite",
  "programmingLanguage": "Shell",
  "runtimePlatform": "Zsh",
  "license": "https://opensource.org/licenses/MIT",
  "author": { "@type": "Person", "@id": "https://landerox.com/#person", "name": "Fernando Landero" }
}
</script>
<!-- markdownlint-enable MD013 -->
