"""The Spanish interface: each English string of the interface, and its
translation.

Keys are the English exactly as the program writes it -- spaces, "…"
and HTML included -- or, for text built from numbers and names, the
template the program passes through ``tr`` before filling it in.  In a
menu title "&" marks the shortcut letter.

Left in English on purpose: diagram names ("Th/Yb vs Nb/Yb - Pearce
2008"), references, element and isotope notation, and what the
diagrams draw -- figures go to journals that publish in English.
"""

CATALOGUE = {
    # ------------------------------------------------------------------
    # Menus
    # ------------------------------------------------------------------
    "&Data": "&Datos",
    "&Map": "&Mapa",
    "&Petrography": "&Petrografía",
    "&Norm": "&Norma",
    "&Classification diagrams": "Diagramas de &clasificación",
    "&Bivariate diagrams": "Diagramas &bivariados",
    "&Spider diagrams": "Diagramas &spider",
    "&Tectonic diagrams": "Diagramas &tectónicos",
    "&Isotopes": "&Isótopos",
    "&Statistics and Anomalies": "&Estadística y anomalías",
    "&References": "&Referencias",
    "Volcanic": "Volcánicas",
    "Plutonic": "Plutónicas",
    "Mafic": "Máficas",
    "Intermediate": "Intermedias",
    "Acid": "Ácidas",
    "Individual": "Individual",
    "Paired": "Pareados",
    "REE (chondrite-normalised)": "REE (normalizadas a condrito)",
    "Multi-elements (PM / N-MORB / CI)": "Multielementos (MP / N-MORB / CI)",
    "Open dashboard": "Abrir panel",
    "Show full bibliography (APA)…": "Mostrar la bibliografía completa (APA)…",
    "Show full bibliography (APA)": "Mostrar la bibliografía completa (APA)",
    "CIPW norm (classical)…": "Norma CIPW (clásica)…",
    "CIPW norm (classical)": "Norma CIPW (clásica)",
    "Streckeisen QAPF — Plutonic…": "Streckeisen QAPF — Plutónicas…",
    "Streckeisen QAPF — Volcanic…": "Streckeisen QAPF — Volcánicas…",
    "Streckeisen QAPF — Plutonic": "Streckeisen QAPF — Plutónicas",
    "Streckeisen QAPF — Volcanic": "Streckeisen QAPF — Volcánicas",
    "Gabbroic rocks — Pl / Px / Ol…": "Rocas gabroicas — Pl / Px / Ol…",
    "Gabbroic rocks — Pl / Px / Ol": "Rocas gabroicas — Pl / Px / Ol",
    "Ultramafic rocks — Ol / Opx / Cpx…": "Rocas ultramáficas — Ol / Opx / Cpx…",
    "Ultramafic rocks — Ol / Opx / Cpx": "Rocas ultramáficas — Ol / Opx / Cpx",
    "Pyroclastic tuffs — Schmid (1981)…": "Tobas piroclásticas — Schmid (1981)…",
    "Pyroclastic tuffs — Schmid (1981)": "Tobas piroclásticas — Schmid (1981)",
    "Pyroclastic rocks — Fisher (1966)…": "Rocas piroclásticas — Fisher (1966)…",
    "Pyroclastic rocks — Fisher (1966)": "Rocas piroclásticas — Fisher (1966)",
    "Isotopes vs SiO₂  (any ratio, δ or ε)…":
        "Isótopos vs SiO₂  (cualquier razón, δ o ε)…",
    "Isotopes vs SiO₂  (any ratio, δ or ε)":
        "Isótopos vs SiO₂  (cualquier razón, δ o ε)",
    "Sample locations and kriging…": "Ubicación de muestras y kriging…",
    "Sample locations and kriging": "Ubicación de muestras y kriging",
    "New session": "Nueva sesión",
    "Open session…": "Abrir sesión…",
    "Open session": "Abrir sesión",
    "Recent sessions": "Sesiones recientes",
    "(no recent sessions)": "(sin sesiones recientes)",
    "Clear list": "Borrar la lista",
    "Save session": "Guardar sesión",
    "Save session as…": "Guardar sesión como…",
    "Save session as": "Guardar sesión como",
    "Import data (.xls / .csv)…": "Importar datos (.xls / .csv)…",
    "Import data (.xls / .csv)": "Importar datos (.xls / .csv)",
    "View data table…": "Ver la tabla de datos…",
    "View data table": "Ver la tabla de datos",
    "Detection limits…": "Límites de detección…",
    "Detection limits": "Límites de detección",
    "Edit plot…": "Editar gráfico…",
    "Edit plot": "Editar gráfico",
    "Plot style preset": "Estilo de gráfico guardado",
    "Save current style…": "Guardar el estilo actual…",
    "Save current style": "Guardar el estilo actual",
    "Load style…": "Cargar estilo…",
    "Load style": "Cargar estilo",
    "Pre-process majors…": "Preprocesar mayores…",
    "Pre-process majors": "Preprocesar mayores",
    "Export": "Exportar",
    "Save statistics report…": "Guardar el reporte estadístico…",
    "Save statistics report": "Guardar el reporte estadístico",
    "Export plot…": "Exportar gráfico…",
    "Export plot": "Exportar gráfico",
    "Copy plot to clipboard": "Copiar el gráfico al portapapeles",
    "Home (welcome screen)": "Inicio (pantalla de bienvenida)",
    "Help": "Ayuda",
    "Keyboard shortcuts…": "Atajos de teclado…",
    "Keyboard shortcuts": "Atajos de teclado",
    "Exit": "Salir",
    "Language / Idioma": "Idioma / Language",
    "← Home": "← Inicio",
    "Home": "Inicio",
    "Navigation": "Navegación",
    "Return to the welcome screen (Ctrl+H)":
        "Volver a la pantalla de bienvenida (Ctrl+H)",
    # Status / tool tips of the menu entries
    "Reset the dataset, styling and every view to a blank state.":
        "Vaciar los datos, el estilo y todas las vistas.",
    "Open a previously saved .birds session file.":
        "Abrir una sesión .birds guardada.",
    "Save the entire current state (data, styles, view settings) to the "
    ".birds file.":
        "Guardar todo el estado actual (datos, estilos, ajustes de las "
        "vistas) en el archivo .birds.",
    "Inspect and edit the loaded sheets in an interactive grid.":
        "Revisar y editar las hojas cargadas en una tabla interactiva.",
    "Change how below-detection values (<x) are substituted — x/2, x/√2 "
    "or blank — without re-importing.":
        "Cambiar cómo se sustituyen los valores bajo el límite de detección "
        "(<x) — x/2, x/√2 o vacío — sin volver a importar.",
    "Save colours, markers and grouping as a reusable .birdstyle file — "
    "independent of the session.":
        "Guardar colores, símbolos y agrupación en un archivo .birdstyle "
        "reutilizable, independiente de la sesión.",
    "Apply a saved .birdstyle so this project's figures match an earlier "
    "one.":
        "Aplicar un .birdstyle guardado para que las figuras de este "
        "proyecto coincidan con las de otro.",
    "Add major oxides re-scaled to 100 wt %, with total iron partitioned "
    "between Fe₂O₃ and FeO, as SiO2_adj, TiO2_adj, … beside the analysed "
    "values.":
        "Agregar los óxidos mayores reescalados al 100 % en peso, con el "
        "hierro total repartido entre Fe₂O₃ y FeO, como SiO2_adj, "
        "TiO2_adj, … junto a los valores analizados.",
    "Open the APA-7 reference list for every diagram, normalisation, "
    "algorithm and process implemented in BIRDS.":
        "Abrir la lista de referencias (APA 7) de cada diagrama, "
        "normalización, algoritmo y proceso de BIRDS.",
    "⁸⁷Sr/⁸⁶Sr vs ¹⁴³Nd/¹⁴⁴Nd with mantle reservoirs, mantle array and "
    "εNd/εSr secondary axes.":
        "⁸⁷Sr/⁸⁶Sr vs ¹⁴³Nd/¹⁴⁴Nd con los reservorios del manto, el "
        "arreglo del manto y ejes secundarios εNd/εSr.",
    "Pb-Pb diagram for crustal vs mantle source identification.":
        "Diagrama Pb-Pb para distinguir fuentes corticales de mantélicas.",
    "Pb diagram with the Northern Hemisphere Reference Line (NHRL; Hart "
    "1984).":
        "Diagrama de Pb con la Línea de Referencia del Hemisferio Norte "
        "(NHRL; Hart 1984).",
    "An isotope ratio, δ value or ε — εNd, εSr and the initial ratios "
    "included — against silica.":
        "Una razón isotópica, valor δ o ε — incluidos εNd, εSr y las "
        "razones iniciales — contra la sílice.",
    "Plot the geographic position of every sample on longitude/latitude "
    "axes, and krige any numeric column across them.":
        "Graficar la posición geográfica de cada muestra en ejes de "
        "longitud/latitud, e interpolar por kriging cualquier columna "
        "numérica.",
    "Compute the classical CIPW normative mineralogy (Cross-Iddings-"
    "Pirsson-Washington 1902). Auto-fills the normative columns into the "
    "dataset and exports a multi-sheet XLSX report.":
        "Calcular la mineralogía normativa CIPW clásica (Cross-Iddings-"
        "Pirsson-Washington 1902). Agrega las columnas normativas a los "
        "datos y exporta un reporte XLSX de varias hojas.",

    # ------------------------------------------------------------------
    # Window, welcome, toolbar
    # ------------------------------------------------------------------
    "Welcome to B.I.R.D.S": "Bienvenido a B.I.R.D.S",
    "Broad Igneous Rocks — Diagrams & Statistics":
        "Broad Igneous Rocks — Diagramas y Estadística",
    "Use <b>Data → Import</b> to load a geochemical dataset, then explore "
    "the menus above.":
        "Usa <b>Datos → Importar</b> para cargar un conjunto de datos "
        "geoquímicos y luego explora los menús de arriba.",
    "Ready - load a dataset to begin":
        "Listo — carga un conjunto de datos para empezar",
    "New session — ready.": "Nueva sesión — lista.",
    "About B.I.R.D.S": "Acerca de B.I.R.D.S",
    "Back": "Atrás",
    "Forward": "Adelante",
    "Back to previous view": "Volver a la vista anterior",
    "Forward to next view": "Ir a la vista siguiente",
    "Pan": "Desplazar",
    "Zoom": "Acercar",
    "Subplots": "Subgráficos",
    "Customize": "Personalizar",
    "Save": "Guardar",
    "Reset original view": "Restablecer la vista original",
    "Left button pans, Right button zooms\nx/y fixes axis, CTRL fixes "
    "aspect":
        "Botón izquierdo desplaza, botón derecho acerca\nx/y fija el eje, "
        "CTRL fija la proporción",
    "Zoom to rectangle\nx/y fixes axis":
        "Acercar a un rectángulo\nx/y fija el eje",
    "Configure subplots": "Configurar los subgráficos",
    "Edit axis, curve and image parameters":
        "Editar los parámetros de ejes, curvas e imagen",
    "Save the figure": "Guardar la figura",
    "Unsaved changes": "Cambios sin guardar",
    "Recover session": "Recuperar la sesión",
    "Recover session?": "¿Recuperar la sesión?",
    "An unsaved B.I.R.D.S session was found from a previous run.\n\n"
    "Would you like to recover it?":
        "Se encontró una sesión de B.I.R.D.S sin guardar de un uso "
        "anterior.\n\n¿Quieres recuperarla?",
    "Recovered unsaved session — use Save session to persist.":
        "Sesión sin guardar recuperada — usa Guardar sesión para "
        "conservarla.",
    "Open B.I.R.D.S session": "Abrir sesión de B.I.R.D.S",
    "Save B.I.R.D.S session": "Guardar sesión de B.I.R.D.S",
    "Read error": "Error de lectura",
    "Save error": "Error al guardar",
    "Export error": "Error al exportar",
    "Export complete": "Exportación terminada",
    "Nothing to export": "Nada que exportar",
    "Open a diagram first, then export it.":
        "Abre primero un diagrama y luego expórtalo.",
    "Open a diagram first, then copy it.":
        "Abre primero un diagrama y luego cópialo.",
    "The figure could not be rasterised.":
        "No se pudo convertir la figura en imagen.",
    "No dataset is loaded. Use Data → Import first.":
        "No hay datos cargados. Usa primero Datos → Importar.",
    "Import a dataset first (Data → Import).":
        "Importa primero un conjunto de datos (Datos → Importar).",
    "Live plot editor will be added in a future release.":
        "El editor de gráficos en vivo llegará en una versión futura.",
    "Load plot style preset": "Cargar un estilo de gráfico",
    "Save plot style preset": "Guardar el estilo de gráfico",
    "Load style preset": "Cargar estilo",
    "Save style preset": "Guardar estilo",

    # ------------------------------------------------------------------
    # Common controls
    # ------------------------------------------------------------------
    "OK": "Aceptar",
    "Cancel": "Cancelar",
    "Close": "Cerrar",
    "Apply": "Aplicar",
    "All": "Todos",
    "None": "Ninguno",
    "Clear": "Borrar",
    "Clear all": "Borrar todo",
    "Select all": "Seleccionar todo",
    "Include": "Incluir",
    "Update plot": "Actualizar el gráfico",
    "Update map": "Actualizar el mapa",
    "Update matrix": "Actualizar la matriz",
    "↻ Refresh": "↻ Actualizar",
    "Export…": "Exportar…",
    "Export table…": "Exportar la tabla…",
    "Export table": "Exportar la tabla",
    "Save as file…": "Guardar como archivo…",
    "⧉ Copy to clipboard": "⧉ Copiar al portapapeles",
    "⧉ Copy list": "⧉ Copiar la lista",
    "Copy all to clipboard": "Copiar todo al portapapeles",
    "Copy plot": "Copiar el gráfico",
    "✓ Copied": "✓ Copiado",
    "✓ Exported": "✓ Exportado",
    "Browse...": "Examinar…",
    "Diagram": "Diagrama",
    "Diagram:": "Diagrama:",
    "Diagram selection": "Selección de diagrama",
    "Selection": "Selección",
    "Rock family:": "Familia de rocas:",
    "Composition:": "Composición:",
    "Major elements": "Elementos mayores",
    "Use majors adjusted to 100 %": "Usar mayores ajustados al 100 %",
    "<span style='color:#5b6478'><b>● As analysed.</b></span> <i>Data → "
    "Pre-process majors…</i> adds adjusted copies (SiO2_adj, …) and keeps "
    "these.":
        "<span style='color:#5b6478'><b>● Como se analizaron.</b></span> "
        "<i>Datos → Preprocesar mayores…</i> agrega copias ajustadas "
        "(SiO2_adj, …) y conserva estos.",
    "Plot SiO2_adj, TiO2_adj, … — the values Data → Pre-process majors… "
    "adjusted — in place of the analysed ones. The same switch appears in "
    "every view that reads major elements.":
        "Graficar SiO2_adj, TiO2_adj, … — los valores que ajustó Datos → "
        "Preprocesar mayores… — en lugar de los analizados. El mismo "
        "interruptor aparece en cada vista que lee elementos mayores.",
    "Axes (labels and font)": "Ejes (etiquetas y letra)",
    "Axes (titles and font)": "Ejes (títulos y letra)",
    "Axes (font applied to every panel)":
        "Ejes (letra aplicada a todos los paneles)",
    "Apex labels (font)": "Etiquetas de los vértices (letra)",
    "X label:": "Etiqueta X:",
    "Y label:": "Etiqueta Y:",
    "X label override:": "Etiqueta X propia:",
    "Y label override:": "Etiqueta Y propia:",
    "Font size:": "Tamaño de letra:",
    "Font family:": "Tipo de letra:",
    "Style:": "Estilo:",
    "Bold": "Negrita",
    "Italic": "Cursiva",
    "Log scale on X": "Escala logarítmica en X",
    "Log scale on Y": "Escala logarítmica en Y",
    "Legend": "Leyenda",
    "Legend (shared across panels)": "Leyenda (común a los paneles)",
    "Show legend": "Mostrar la leyenda",
    "Title:": "Título:",
    "Location:": "Ubicación:",
    "Grouping": "Agrupación",
    "<b>Show groups:</b>": "<b>Mostrar grupos:</b>",
    "Separate plot by group (facet)":
        "Un gráfico por grupo (facetas)",
    "One panel per visible group, each the whole diagram with that "
    "group's samples, under one legend.":
        "Un panel por cada grupo visible, cada uno con el diagrama "
        "completo y las muestras de ese grupo, bajo una sola leyenda.",
    "Rock-type filter": "Filtro por tipo de roca",
    "Auto-filter by Rock_Type (Volcanic / Plutonic)":
        "Filtrar por Rock_Type (volcánicas / plutónicas)",
    "Composition filter": "Filtro por composición",
    "Auto-filter samples by SiO₂ range":
        "Filtrar muestras por el intervalo de SiO₂",
    "Annotations": "Anotaciones",
    "Line": "Línea",
    "Arrow": "Flecha",
    "Text": "Texto",
    "Identify sample": "Identificar muestra",
    "No tool active.": "Ninguna herramienta activa.",
    "Pick a tool, then click on the plot.  Lines / arrows need two "
    "clicks (start + end); text and sample-ID just one.":
        "Elige una herramienta y haz clic en el gráfico. Líneas y flechas "
        "necesitan dos clics (inicio y fin); texto e identificación, uno.",
    "Each annotation belongs to the panel you click in, and stays with "
    "that X-Y pair when the grid is rearranged.":
        "Cada anotación pertenece al panel en que haces clic y se queda "
        "con ese par X-Y aunque se reacomode la cuadrícula.",
    "Double-click a row to delete it.":
        "Haz doble clic en una fila para borrarla.",
    "Hide samples whose Rock_Type doesn't match the current submenu "
    "(Volcanic ↔ Plutonic).  Empty Rock_Type is kept.":
        "Ocultar las muestras cuyo Rock_Type no coincide con el submenú "
        "actual (volcánicas ↔ plutónicas). Un Rock_Type vacío se "
        "conserva.",
    "When you open the Volcanic submenu, samples with Rock_Type = "
    "Plutonic are hidden, and vice versa. Samples with an empty "
    "Rock_Type are kept on both sides.":
        "Al abrir el submenú Volcánicas se ocultan las muestras con "
        "Rock_Type = Plutonic, y al revés. Las muestras con Rock_Type "
        "vacío se conservan en ambos.",
    "Each Verma multidim diagram is calibrated on a specific SiO₂ range "
    "(ultrabasic, basic, intermediate or acid).  When this is on, samples "
    "outside that range are hidden so they don't fall in arbitrary "
    "discriminant fields.":
        "Cada diagrama multidimensional de Verma está calibrado para un "
        "intervalo de SiO₂ (ultrabásico, básico, intermedio o ácido). "
        "Activado, se ocultan las muestras fuera de ese intervalo para "
        "que no caigan en campos discriminantes arbitrarios.",
    "<b>Filter disabled.</b> Showing all samples.":
        "<b>Filtro desactivado.</b> Se muestran todas las muestras.",
    "<b>Rock_Type column not found</b> — showing all samples.":
        "<b>No se encontró la columna Rock_Type</b> — se muestran todas "
        "las muestras.",
    "<b>Rock_Type:</b> column not found — all samples shown.":
        "<b>Rock_Type:</b> no se encontró la columna — se muestran todas "
        "las muestras.",
    "<b>Rock_Type filter disabled.</b> Showing all samples regardless of "
    "family.":
        "<b>Filtro por Rock_Type desactivado.</b> Se muestran todas las "
        "muestras sin importar la familia.",
    "<b>Warning:</b> No SiO₂ column found (expected one of SiO2 / "
    "SiO2_adj).  Showing all samples.":
        "<b>Aviso:</b> no se encontró una columna de SiO₂ (se esperaba "
        "SiO2 o SiO2_adj). Se muestran todas las muestras.",
    "Not active — current diagram has no SiO₂ filter.":
        "Inactivo — el diagrama actual no tiene filtro de SiO₂.",
    "No data": "Sin datos",
    "No dataset loaded.": "No hay datos cargados.",
    "No dataset loaded.  Import via Data → Import.":
        "No hay datos cargados. Impórtalos con Datos → Importar.",
    "Select a diagram from the menu to begin.":
        "Elige un diagrama del menú para empezar.",
    "Select a diagram from the controls panel.":
        "Elige un diagrama en el panel de controles.",
    "Load a dataset via Data → Import to start plotting.":
        "Carga datos con Datos → Importar para empezar a graficar.",
    "(template not implemented yet)": "(plantilla aún no implementada)",
    "Use the controls on the left to modify axis labels, legend and "
    "grouping. The global style is managed from Data → Edit plot.":
        "Usa los controles de la izquierda para cambiar las etiquetas de "
        "los ejes, la leyenda y la agrupación. El estilo general se "
        "maneja en Datos → Editar gráfico.",
    "Use the panel on the left. Per-group styling is in Data → Edit "
    "plot.":
        "Usa el panel de la izquierda. El estilo de cada grupo está en "
        "Datos → Editar gráfico.",
    "Per-group styling lives in Data → Edit plot.":
        "El estilo de cada grupo está en Datos → Editar gráfico.",

    # ------------------------------------------------------------------
    # Edit plot
    # ------------------------------------------------------------------
    "Edit plot style": "Editar el estilo del gráfico",
    "Configure marker style, colours and grouping used by every plot in "
    "B.I.R.D.S. Pick up to three columns to group your samples — names "
    "auto-fill from the data, you can still edit them.":
        "Configura los símbolos, colores y la agrupación que usan todos "
        "los gráficos de B.I.R.D.S. Elige hasta tres columnas para "
        "agrupar tus muestras: los nombres se llenan desde los datos y "
        "puedes editarlos.",
    "Marker style": "Estilo de símbolo",
    "Point size:": "Tamaño de punto:",
    "Transparency (alpha):": "Transparencia (alfa):",
    "Sample grouping": "Agrupación de muestras",
    "Grouping column 1 (primary):": "Columna de agrupación 1 (principal):",
    "Grouping column 2 (optional):": "Columna de agrupación 2 (opcional):",
    "Grouping column 3 (optional):": "Columna de agrupación 3 (opcional):",
    "Number of groups (2–{n}):": "Número de grupos (2–{n}):",
    "Found {total} unique combinations — showing the first {n}.":
        "Se encontraron {total} combinaciones únicas — se muestran las "
        "primeras {n}.",
    "Order": "Orden",
    "On": "Ver",
    "Group name": "Nombre del grupo",
    "Colour": "Color",
    "Symbol": "Símbolo",
    "Size": "Tamaño",
    "Sym": "Sím.",
    "Hull": "Env.",
    "Auto": "Auto",
    "Group {n} name": "Nombre del grupo {n}",
    "Use the ↑ / ↓ buttons to set the draw and legend order. Top of the "
    "list is drawn first (behind), bottom of the list is drawn last (on "
    "top).":
        "Usa los botones ↑ / ↓ para fijar el orden de dibujo y de la "
        "leyenda. Lo de arriba se dibuja primero (atrás); lo de abajo, "
        "al final (encima).",
    "Show this group on every plot": "Mostrar este grupo en todos los gráficos",
    "Untick to hide this group from every plot and from the legend.":
        "Desmarca para ocultar este grupo de todos los gráficos y de la "
        "leyenda.",
    "Move this group up (drawn earlier — behind the others).":
        "Subir este grupo (se dibuja antes, detrás de los demás).",
    "Move this group down (drawn later — on top of the others).":
        "Bajar este grupo (se dibuja después, encima de los demás).",
    "Each group's symbol size; Auto follows the Point size above":
        "Tamaño del símbolo de cada grupo; Auto sigue el Tamaño de punto "
        "de arriba",
    "This group's symbol size, in points — larger to make the group "
    "stand out. Auto follows the Point size above.":
        "Tamaño del símbolo de este grupo, en puntos: más grande para "
        "destacarlo. Auto sigue el Tamaño de punto de arriba.",
    "Scatter the individual sample points":
        "Dibujar cada muestra como punto",
    "Tick to scatter the individual sample points with the marker above. "
    "Untick to hide the points (e.g. when you only want the convex-hull "
    "envelope to act as a coloured field).":
        "Marca para dibujar cada muestra con el símbolo de arriba. "
        "Desmarca para ocultar los puntos (por ejemplo, si solo quieres "
        "la envolvente como un campo de color).",
    "Shade this group with a translucent convex hull":
        "Sombrear este grupo con una envolvente convexa translúcida",
    "Tick to draw a translucent convex hull around this group. Combine "
    "with 'symbol off' to show the field only, or with 'symbol on' to "
    "overlay both.":
        "Marca para dibujar una envolvente convexa translúcida alrededor "
        "de este grupo. Sin símbolos muestra solo el campo; con símbolos, "
        "ambos.",

    # ------------------------------------------------------------------
    # Import, detection limits, pre-process
    # ------------------------------------------------------------------
    "Import geochemical dataset": "Importar datos geoquímicos",
    "Import": "Importar",
    "Select dataset": "Seleccionar datos",
    "Select a CSV, TSV or Excel file containing your geochemical data. "
    "Each row should correspond to one sample, each column to an element "
    "/ oxide concentration.":
        "Elige un archivo CSV, TSV o Excel con tus datos geoquímicos. "
        "Cada fila debe ser una muestra y cada columna la concentración "
        "de un elemento u óxido.",
    "No file selected": "Ningún archivo elegido",
    "No file loaded.": "Ningún archivo cargado.",
    "Excel options": "Opciones de Excel",
    "Bulk sheet (samples × oxides / traces / REE):":
        "Hoja de roca total (muestras × óxidos / trazas / REE):",
    "Also import an Isotopes sheet and join it by Sample_Name":
        "Importar también una hoja de isótopos y unirla por Sample_Name",
    "Also import a Petrography sheet (modal mineralogy) and join it by "
    "Sample_Name":
        "Importar también una hoja de petrografía (mineralogía modal) y "
        "unirla por Sample_Name",
    "Isotopes sheet:": "Hoja de isótopos:",
    "Petrography sheet:": "Hoja de petrografía:",
    "Preview (first 20 rows)": "Vista previa (primeras 20 filas)",
    "Below-detection values": "Valores bajo el límite de detección",
    "Values like '<0.5' or 'b.d.l.':": "Valores como '<0.5' o 'b.d.l.':",
    "Substitution:": "Sustitución:",
    "Rule:": "Regla:",
    "<span style='color:#8a6d1a;'>Only cells with a reported limit "
    "(<i>&lt;x</i>) change. Textual markers (<i>b.d.l.</i>, <i>n.d.</i>) "
    "carry no limit and stay blank under every policy.<br>If you have "
    "already run Pre-process, run it again afterwards so the rewritten "
    "cells are rescaled with the rest.</span>":
        "<span style='color:#8a6d1a;'>Solo cambian las celdas con un "
        "límite reportado (<i>&lt;x</i>). Las marcas de texto "
        "(<i>b.d.l.</i>, <i>n.d.</i>) no traen límite y quedan vacías con "
        "cualquier regla.<br>Si ya corriste el preprocesado, córrelo de "
        "nuevo para que las celdas reescritas se reescalen con las "
        "demás.</span>",
    "Pre-process major elements": "Preprocesar los elementos mayores",
    "Re-scale the major oxides so each sample sums to 100 wt % and "
    "partition total iron between Fe₂O₃ and FeO using a published rule. "
    "Applying adds the adjusted values as new columns — SiO2_adj, "
    "TiO2_adj, … — and keeps the analysed ones. The <b>Major elements</b> "
    "switch in each view chooses which the diagrams use; it turns to "
    "adjusted when you apply.":
        "Reescalar los óxidos mayores para que cada muestra sume 100 % en "
        "peso y repartir el hierro total entre Fe₂O₃ y FeO con una regla "
        "publicada. Al aplicar se agregan los valores ajustados como "
        "columnas nuevas — SiO2_adj, TiO2_adj, … — y se conservan los "
        "analizados. El interruptor <b>Elementos mayores</b> de cada "
        "vista elige cuáles usan los diagramas; pasa a ajustados al "
        "aplicar.",
    "100 % adjustment": "Ajuste al 100 %",
    "Iron partition": "Reparto del hierro",
    "Method:": "Método:",
    "Fixed ratio (if used):": "Razón fija (si se usa):",
    "Anhydrous zeros LOI / H₂O / CO₂ before rescaling. Simple keeps "
    "volatiles in the row sum.":
        "Anhidro pone en cero LOI / H₂O / CO₂ antes de reescalar. Simple "
        "conserva los volátiles en la suma.",
    "Middlemost (1989): Fe₂O₃/FeO of the sample's TAS field, Table I. Le "
    "Maitre (1976): FeO/(FeO+Fe₂O₃) = 0.93 − 0.0042 SiO₂ − 0.022 "
    "(Na₂O+K₂O) for volcanic rocks, 0.88 − 0.0016 SiO₂ − 0.027 (Na₂O+K₂O) "
    "for plutonic ones (by Rock_Type; blank: volcanic). The fixed ratio is "
    "Fe₂O₃/(Fe₂O₃+FeO). FeOt is conserved by all rules.":
        "Middlemost (1989): Fe₂O₃/FeO del campo TAS de la muestra, Tabla "
        "I. Le Maitre (1976): FeO/(FeO+Fe₂O₃) = 0.93 − 0.0042 SiO₂ − "
        "0.022 (Na₂O+K₂O) para rocas volcánicas, 0.88 − 0.0016 SiO₂ − "
        "0.027 (Na₂O+K₂O) para plutónicas (según Rock_Type; vacío: "
        "volcánica). La razón fija es Fe₂O₃/(Fe₂O₃+FeO). Todas las reglas "
        "conservan el FeOt.",
    "Preview (first 5 samples, major oxides only):":
        "Vista previa (primeras 5 muestras, solo óxidos mayores):",
    "⚠  No major-oxide columns recognised (expected SiO2, TiO2, Al2O3, …).":
        "⚠  No se reconocen columnas de óxidos mayores (se esperaba SiO2, "
        "TiO2, Al2O3, …).",
    "⚠  No dataset loaded — import data first.":
        "⚠  No hay datos cargados — importa datos primero.",
    "Pre-process failed: {exc}": "Falló el preprocesado: {exc}",
    "Previewing {n} of {total} samples. Apply adds the adjusted values as "
    "*_adj columns; the analysed values are kept.":
        "Vista previa de {n} de {total} muestras. Aplicar agrega los "
        "valores ajustados como columnas *_adj; los analizados se "
        "conservan.",

    # ------------------------------------------------------------------
    # Data table
    # ------------------------------------------------------------------
    "Data table": "Tabla de datos",
    "Inspect and edit the loaded sheets in place.  Edits are applied to "
    "the working dataset immediately — re-render any diagram (Ctrl+R) to "
    "see them.  Amber cells were below the detection limit at import.  "
    "Green columns at the end of the Data sheet are calculated per "
    "sample — Mg#, trace ratios, alteration indices and anomalies — and "
    "follow the data.":
        "Revisa y edita las hojas cargadas aquí mismo. Los cambios se "
        "aplican de inmediato a los datos de trabajo: vuelve a dibujar "
        "cualquier diagrama (Ctrl+R) para verlos. Las celdas ámbar "
        "estaban bajo el límite de detección al importar. Las columnas "
        "verdes al final de la hoja Data se calculan por muestra — Mg#, "
        "razones de trazas, índices de alteración y anomalías — y siguen "
        "a los datos.",
    "Sheet:": "Hoja:",
    "Filter:": "Filtro:",
    "Type to filter rows (matches any column)…":
        "Escribe para filtrar filas (busca en todas las columnas)…",
    "↶ Undo": "↶ Deshacer",
    "↷ Redo": "↷ Rehacer",
    "+ Row": "+ Fila",
    "− Rows": "− Filas",
    "+ Column": "+ Columna",
    "− Columns": "− Columnas",
    "Append an empty sample row.": "Agregar una fila vacía de muestra.",
    "Delete every row touched by the current selection.":
        "Borrar todas las filas que toca la selección.",
    "Add a column — handy for a Group or Rock_type the source file did "
    "not carry.":
        "Agregar una columna — útil para un Group o Rock_type que el "
        "archivo original no traía.",
    "Delete every column touched by the current selection.":
        "Borrar todas las columnas que toca la selección.",
    "Reload from dataset": "Recargar desde los datos",
    "Re-read the sheet from the data manager (e.g. after a new import or "
    "pre-processing run).":
        "Volver a leer la hoja (por ejemplo, tras una importación o un "
        "preprocesado).",
    "Calculated columns: Mg#, trace ratios, alteration indices and "
    "anomalies":
        "Columnas calculadas: Mg#, razones de trazas, índices de "
        "alteración y anomalías",
    "Append, per sample, the values the Statistics view summarises.  "
    "Read-only and never saved into the data: they are recomputed "
    "whenever a value changes.":
        "Agregar, por muestra, los valores que resume la vista de "
        "Estadística. Son de solo lectura y nunca se guardan en los "
        "datos: se recalculan cuando cambia un valor.",
    "Anomaly reference (chondrite):": "Referencia de anomalías (condrito):",
    "The chondrite the REE anomalies and (La/Yb)N-type ratios are "
    "normalised to — the same choice as in Statistics.":
        "El condrito al que se normalizan las anomalías de REE y las "
        "razones tipo (La/Yb)N — el mismo que en Estadística.",
    "Split rows by group": "Separar las filas por grupo",
    "Prepend the grouping column set in Data → Edit plot and order the "
    "rows so each group reads as one block.":
        "Anteponer la columna de agrupación de Datos → Editar gráfico y "
        "ordenar las filas para que cada grupo quede en un bloque.",
    "Save this sheet — every row, in file order — as Excel or CSV, with "
    "the calculated columns when they are shown.":
        "Guardar esta hoja — todas las filas, en el orden del archivo — "
        "como Excel o CSV, con las columnas calculadas si se muestran.",
    "This sheet is empty — import a dataset first.":
        "Esta hoja está vacía — importa datos primero.",
    "This sheet is empty — import a dataset first (Data → Import).":
        "Esta hoja está vacía — importa datos primero (Datos → Importar).",
    "Add column": "Agregar columna",
    "Add row": "Agregar fila",
    "Delete rows": "Borrar filas",
    "Delete columns": "Borrar columnas",
    "Name:": "Nombre:",
    "Give the column a name.": "Ponle un nombre a la columna.",
    "e.g. Rock_type, Nd143_144, Group": "p. ej. Rock_type, Nd143_144, Group",
    "Select at least one cell in the rows you want to delete.":
        "Selecciona al menos una celda en las filas que quieres borrar.",
    "Select at least one cell in the columns you want to delete.":
        "Selecciona al menos una celda en las columnas que quieres "
        "borrar.",
    "The green columns are calculated from the data and cannot be "
    "deleted; untick “Calculated columns” to hide them.":
        "Las columnas verdes se calculan de los datos y no se pueden "
        "borrar; desmarca “Columnas calculadas” para ocultarlas.",
    "Nothing to undo.": "Nada que deshacer.",
    "Nothing to redo.": "Nada que rehacer.",
    "Exported {rows} rows and {cols} columns{extra} to {name}.":
        "Se exportaron {rows} filas y {cols} columnas{extra} a {name}.",
    "Could not save the table:\n{exc}": "No se pudo guardar la tabla:\n{exc}",
    "Undid: {what}": "Deshecho: {what}",
    "Redid: {what}": "Rehecho: {what}",
    "Row added — {n} rows. Fill it in and re-render (Ctrl+R).":
        "Fila agregada — {n} filas. Llénala y vuelve a dibujar (Ctrl+R).",
    "Column '{name}' added. Grouping columns are picked up by Data → Edit "
    "plot.":
        "Columna '{name}' agregada. Las columnas de agrupación se eligen "
        "en Datos → Editar gráfico.",
    "'{name}' already exists in this sheet.":
        "'{name}' ya existe en esta hoja.",

    # ------------------------------------------------------------------
    # Export
    # ------------------------------------------------------------------
    "Export the active diagram. Use a vector format (.pdf / .svg / .eps) "
    "for journal submissions and downstream editing, or a raster format "
    "(.png / .jpg) for presentations and web.":
        "Exporta el diagrama activo. Usa un formato vectorial (.pdf / "
        ".svg / .eps) para revistas y para editarlo después, o uno de "
        "imagen (.png / .jpg) para presentaciones y la web.",
    "Destination": "Destino",
    "Click 'Browse' to choose a file…":
        "Haz clic en 'Examinar' para elegir un archivo…",
    "Format:": "Formato:",
    "Journal figure size": "Tamaño de figura para revista",
    "Preset:": "Revista:",
    "Aspect ratio:": "Proporción:",
    "Width:": "Ancho:",
    "Height:": "Alto:",
    "Sets the figure width to the journal's printed column width, so the "
    "typesetter doesn't rescale (and shrink) your fonts.":
        "Ajusta el ancho de la figura al de la columna impresa de la "
        "revista, para que el editor no la reescale (ni achique tus "
        "letras).",
    "Scale text so axis labels print at the size below":
        "Escalar el texto para que las etiquetas se impriman al tamaño "
        "de abajo",
    "Font sizes are absolute points, so shrinking a 7-inch figure to a "
    "3.5-inch column makes the text look twice as big.  Tick this to "
    "rescale every label, tick and legend entry so they land at the "
    "target size in the printed figure.":
        "Los tamaños de letra son puntos absolutos: al reducir una figura "
        "de 7 pulgadas a una columna de 3.5, el texto se ve el doble de "
        "grande. Marca esto para reescalar etiquetas, marcas y leyenda "
        "al tamaño deseado en la figura impresa.",
    "Target label size:": "Tamaño de las etiquetas:",
    "Most journals ask for 7-9 pt in the final figure; below 6 pt is "
    "usually rejected.":
        "La mayoría de las revistas piden 7-9 pt en la figura final; "
        "menos de 6 pt suele rechazarse.",
    "Render options": "Opciones de salida",
    "Resolution:": "Resolución:",
    "Tight bounding box (trim white margins)":
        "Recorte ajustado (quitar márgenes blancos)",
    "Transparent background (PNG / SVG only)":
        "Fondo transparente (solo PNG / SVG)",
    "Please choose a destination file.": "Elige un archivo de destino.",
    "Output: {mm_w:.0f} × {mm_h:.0f} mm ({w:.2f} × {h:.2f} in) — {px_w} × "
    "{px_h} px at {dpi} dpi":
        "Salida: {mm_w:.0f} × {mm_h:.0f} mm ({w:.2f} × {h:.2f} in) — "
        "{px_w} × {px_h} px a {dpi} dpi",
    "Custom (set width / height below)":
        "Personalizado (ancho / alto abajo)",
    "PDF (.pdf) — vector (recommended for journals)":
        "PDF (.pdf) — vectorial (recomendado para revistas)",
    "PNG (.png) — raster": "PNG (.png) — imagen",
    "JPEG (.jpg) — raster": "JPEG (.jpg) — imagen",
    "SVG (.svg) — vector": "SVG (.svg) — vectorial",
    "EPS (.eps) — vector (PostScript)": "EPS (.eps) — vectorial (PostScript)",
    "4 : 3 (standard)": "4 : 3 (estándar)",
    "1 : 1 (square — ternary plots)": "1 : 1 (cuadrada — ternarios)",
    "3 : 2 (wide)": "3 : 2 (ancha)",
    "16 : 9 (very wide)": "16 : 9 (muy ancha)",
    "Golden ratio": "Proporción áurea",

    # ------------------------------------------------------------------
    # Classification, tectonic, petrography
    # ------------------------------------------------------------------
    "<i>Modal-percent ternaries from the Petrography sheet — hover ⓘ for "
    "column names.</i>":
        "<i>Ternarios de porcentaje modal de la hoja de petrografía — "
        "pasa el cursor por ⓘ para ver las columnas.</i>",
    "<b>Petrographic ternaries</b> read modal-percentage columns "
    "(Q_mode, A_mode, Pl_mode, Px_mode, Ol_mode, Crystal_pct …) from the "
    "<b>Petrography</b> sheet, joined to the bulk dataset through "
    "<code>Sample_Name</code> at import time.":
        "Los <b>ternarios petrográficos</b> leen columnas de porcentaje "
        "modal (Q_mode, A_mode, Pl_mode, Px_mode, Ol_mode, Crystal_pct …) "
        "de la hoja <b>Petrography</b>, unida a los datos de roca total "
        "por <code>Sample_Name</code> al importar.",

    # ------------------------------------------------------------------
    # Bivariate
    # ------------------------------------------------------------------
    "Bivariate diagrams": "Diagramas bivariados",
    "Bivariate diagrams – Individual": "Diagramas bivariados – Individual",
    "Bivariate diagrams – Paired": "Diagramas bivariados – Pareados",
    "Plot one element/oxide against another. Optional reservoir overlays "
    "at the bottom of the left panel.":
        "Graficar un elemento u óxido contra otro. Abajo del panel "
        "izquierdo puedes superponer reservorios.",
    "Pick a set of X and Y variables to build a panel grid (ggpairs-"
    "style). Editing options apply to every panel.":
        "Elige variables X e Y para armar una cuadrícula de paneles "
        "(estilo ggpairs). Las opciones se aplican a todos los paneles.",
    "Variables": "Variables",
    "Variables (multi-select)": "Variables (selección múltiple)",
    "X variable:": "Variable X:",
    "Y variable:": "Variable Y:",
    "X variables:": "Variables X:",
    "Y variables:": "Variables Y:",
    "+ Add": "+ Agregar",
    "Column or expression (e.g. La/Yb)":
        "Columna o expresión (p. ej. La/Yb)",
    "Column or expression (e.g. Ti/1000)":
        "Columna o expresión (p. ej. Ti/1000)",
    "Custom expression — e.g. La/Yb": "Expresión propia — p. ej. La/Yb",
    "Custom expression — e.g. (La+Ce)/2":
        "Expresión propia — p. ej. (La+Ce)/2",
    "Add this expression to the X list (then click it to select).":
        "Agregar esta expresión a la lista X (luego haz clic para "
        "elegirla).",
    "Add this expression to the Y list (then click it to select).":
        "Agregar esta expresión a la lista Y (luego haz clic para "
        "elegirla).",
    "<i>Type a column or a math expression — hover ⓘ for examples.</i>":
        "<i>Escribe una columna o una expresión — pasa el cursor por ⓘ "
        "para ver ejemplos.</i>",
    "<b>Pick a column from the dropdown, or type an expression.</b><br>"
    "<br>Operators: + &minus; * / **<br>Functions: log, log10, ln, exp, "
    "sqrt, abs<br><br>Examples:<br>&nbsp;&nbsp;<code>La/Yb</code><br>"
    "&nbsp;&nbsp;<code>Ti/1000</code><br>&nbsp;&nbsp;<code>(La+Ce)/2"
    "</code><br>&nbsp;&nbsp;<code>log(Sr/Y)</code><br>&nbsp;&nbsp;<code>"
    "sqrt(La*Yb)</code>":
        "<b>Elige una columna de la lista o escribe una expresión.</b>"
        "<br><br>Operadores: + &minus; * / **<br>Funciones: log, log10, "
        "ln, exp, sqrt, abs<br><br>Ejemplos:<br>&nbsp;&nbsp;<code>La/Yb"
        "</code><br>&nbsp;&nbsp;<code>Ti/1000</code><br>&nbsp;&nbsp;<code>"
        "(La+Ce)/2</code><br>&nbsp;&nbsp;<code>log(Sr/Y)</code><br>"
        "&nbsp;&nbsp;<code>sqrt(La*Yb)</code>",
    "Pick 1 X + several Y (or vice-versa) for a Harker grid; Ctrl/Cmd or "
    "Shift to multi-select. Type a math expression and click <b>+ Add</b> "
    "to use derived axes (purple items).":
        "Elige 1 X y varias Y (o al revés) para una cuadrícula tipo "
        "Harker; Ctrl/Cmd o Mayús para elegir varias. Escribe una "
        "expresión y haz clic en <b>+ Agregar</b> para usar ejes "
        "derivados.",
    "Grid layout:": "Disposición:",
    "Linear regression": "Regresión lineal",
    "Add linear regression line": "Agregar la recta de regresión",
    "Fit per group (else: overall)": "Ajustar por grupo (si no, global)",
    "Shade 95 % confidence interval": "Sombrear el intervalo de confianza 95 %",
    "Show equation + R² in legend": "Mostrar la ecuación y R² en la leyenda",
    "Pick X and Y variables.": "Elige las variables X e Y.",
    "Pick at least one X variable and one Y variable on the left to build "
    "the paired grid.":
        "Elige al menos una variable X y una Y a la izquierda para armar "
        "la cuadrícula.",
    "Cannot evaluate axis expression:\n\n  {exc}\n\nAllowed operators: + "
    "− * / **\nAllowed functions: log, log10, ln, exp, sqrt, abs":
        "No se puede evaluar la expresión del eje:\n\n  {exc}\n\n"
        "Operadores: + − * / **\nFunciones: log, log10, ln, exp, sqrt, abs",
    "Reservoirs (reference compositions)":
        "Reservorios (composiciones de referencia)",
    "Tick reservoirs to overlay them on the plot. Sources are cited next "
    "to each entry. Major elements in wt.%, traces in ppm.":
        "Marca reservorios para superponerlos en el gráfico. Cada uno "
        "cita su fuente. Mayores en % en peso, trazas en ppm.",
    "Tick reservoirs to overlay them on the plot. Sources are cited next "
    "to each entry. Major elements in wt.%, traces in ppm. Rocks given as "
    "major elements only (KLB-1, KR4003, MIX1G) have no pattern here; "
    "plot them in Bivariate.":
        "Marca reservorios para superponerlos en el gráfico. Cada uno "
        "cita su fuente. Mayores en % en peso, trazas en ppm. Las rocas "
        "con solo elementos mayores (KLB-1, KR4003, MIX1G) no tienen "
        "patrón aquí; grafícalas en Bivariados.",

    # ------------------------------------------------------------------
    # Spider
    # ------------------------------------------------------------------
    "Multi-element diagram": "Diagrama multielemental",
    "REE spider diagram — chondrite / shale normalised":
        "Diagrama spider de REE — normalizado a condrito / lutita",
    "Lanthanides La → Lu plotted in atomic-number order. Pick a "
    "chondrite (igneous) or shale composite (sedimentary) reference on "
    "the left.":
        "Lantánidos La → Lu en orden de número atómico. Elige a la "
        "izquierda una referencia de condrito (ígneas) o de lutita "
        "compuesta (sedimentarias).",
    "Incompatible elements ordered after Sun & McDonough (1989) / "
    "Rollinson & Pease (2021) Table 4.9. Major elements K, Ti and P are "
    "auto-converted from wt.% oxide to ppm element.":
        "Elementos incompatibles ordenados según Sun & McDonough (1989) / "
        "Rollinson & Pease (2021), tabla 4.9. K, Ti y P se convierten "
        "solos de % en peso de óxido a ppm de elemento.",
    "Normalisation reference": "Referencia de normalización",
    "Pick a published reference composition. Sample values are divided "
    "by the corresponding element value in the reference.":
        "Elige una composición de referencia publicada. Los valores de "
        "las muestras se dividen entre el del mismo elemento en la "
        "referencia.",
    "Pick a normalisation reference on the left.":
        "Elige una referencia de normalización a la izquierda.",
    "Include Y in the pattern (between Dy and Ho)":
        "Incluir Y en el patrón (entre Dy y Ho)",
    "Elements to plot": "Elementos a graficar",
    "Tick the trace elements to include on the spider diagram. Greyed-out "
    "elements are absent from the current dataset or from the chosen "
    "normaliser.":
        "Marca los elementos traza del diagrama spider. Los grises no "
        "están en los datos o en la referencia elegida.",
    "Plot mode": "Modo de gráfico",
    "Individual sample lines": "Una línea por muestra",
    "Group summary (median + min–max envelope)":
        "Resumen por grupo (mediana + envolvente mín–máx)",
    "Connect across missing elements (no breaks)":
        "Unir sobre elementos faltantes (sin cortes)",
    "Untick to keep the visible gap at every element a sample doesn't "
    "have a value for; tick to bridge over them so the polyline reads as "
    "a single connected pattern.":
        "Desmarca para dejar un hueco en cada elemento sin valor; marca "
        "para unirlos y que la línea se lea como un patrón continuo.",
    "Envelope band:": "Banda de la envolvente:",
    "Statistic for the shaded group envelope (enable per group with the "
    "'shaded' flag in Data → Edit plot).":
        "Estadístico de la envolvente sombreada de cada grupo (se activa "
        "con Envolv. en Datos → Editar gráfico).",
    "Min – Max": "Mín – Máx",
    "Reservoir patterns (overlay reference lines)":
        "Patrones de reservorios (líneas de referencia)",
    "<b>Reservoir line styles:</b>": "<b>Estilo de las líneas:</b>",
    "Line colour": "Color de línea",
    "Line style": "Tipo de línea",
    "Line width (pt)": "Grosor de línea (pt)",
    "Marker on each element": "Símbolo en cada elemento",
    "All elements have been unticked. Tick at least one in 'Elements to "
    "plot' on the left.":
        "Se desmarcaron todos los elementos. Marca al menos uno en "
        "'Elementos a graficar', a la izquierda.",
    "None of the reference elements were found in the dataset. Check "
    "that column names match standard element symbols (La, Ce, Nd, … or "
    "SiO2/K2O for major elements).":
        "No se encontró en los datos ningún elemento de la referencia. "
        "Revisa que las columnas usen los símbolos estándar (La, Ce, Nd, "
        "… o SiO2/K2O para los mayores).",
    "Reference '{name}' not found.": "No se encontró la referencia '{name}'.",
    "Per-group styling lives in Data → Edit plot. Use the panel on the "
    "left to change normalisation, fonts, legend and reservoirs.":
        "El estilo de cada grupo está en Datos → Editar gráfico. Usa el "
        "panel de la izquierda para cambiar la normalización, la letra, "
        "la leyenda y los reservorios.",

    # ------------------------------------------------------------------
    # Isotopes
    # ------------------------------------------------------------------
    "Isotopes": "Isótopos",
    "Isotope diagrams": "Diagramas de isótopos",
    "Sr-Nd inputs": "Datos de Sr-Nd",
    "Pb inputs": "Datos de Pb",
    "⁸⁷Sr/⁸⁶Sr column:": "Columna ⁸⁷Sr/⁸⁶Sr:",
    "¹⁴³Nd/¹⁴⁴Nd column:": "Columna ¹⁴³Nd/¹⁴⁴Nd:",
    "²⁰⁶Pb/²⁰⁴Pb column:": "Columna ²⁰⁶Pb/²⁰⁴Pb:",
    "²⁰⁷Pb/²⁰⁴Pb column:": "Columna ²⁰⁷Pb/²⁰⁴Pb:",
    "²⁰⁸Pb/²⁰⁴Pb column:": "Columna ²⁰⁸Pb/²⁰⁴Pb:",
    "Age correction → initial ratios + ε":
        "Corrección por edad → razones iniciales + ε",
    "Source:": "Origen:",
    "Single age:": "Edad única:",
    "Age column:": "Columna de edad:",
    "⁸⁷Rb/⁸⁶Sr (parent):": "⁸⁷Rb/⁸⁶Sr (padre):",
    "¹⁴⁷Sm/¹⁴⁴Nd (parent):": "¹⁴⁷Sm/¹⁴⁴Nd (padre):",
    "<i>Missing parent ratios are derived from Rb/Sr and Sm/Nd — hover ⓘ "
    "for the constants.</i>":
        "<i>Las razones padre que falten se derivan de Rb/Sr y Sm/Nd — "
        "pasa el cursor por ⓘ para ver las constantes.</i>",
    "If the parent columns are missing, B.I.R.D.S derives them from "
    "elemental Rb/Sr and Sm/Nd: ⁸⁷Rb/⁸⁶Sr ≈ 2.894 × Rb/Sr; ¹⁴⁷Sm/¹⁴⁴Nd ≈ "
    "0.6043 × Sm/Nd.":
        "Si faltan las columnas padre, B.I.R.D.S las deriva de Rb/Sr y "
        "Sm/Nd elementales: ⁸⁷Rb/⁸⁶Sr ≈ 2.894 × Rb/Sr; ¹⁴⁷Sm/¹⁴⁴Nd ≈ "
        "0.6043 × Sm/Nd.",
    "Mantle reservoirs": "Reservorios del manto",
    "DM — Depleted MORB Mantle": "DM — Manto empobrecido (MORB)",
    "PREMA — Prevalent Mantle": "PREMA — Manto prevaleciente",
    "HIMU — High-µ": "HIMU — µ alto",
    "BSE — Bulk Silicate Earth": "BSE — Tierra silicatada total",
    "EMI — Enriched Mantle I": "EMI — Manto enriquecido I",
    "EMII — Enriched Mantle II": "EMII — Manto enriquecido II",
    "Reference lines": "Líneas de referencia",
    "Mantle array (Sr-Nd)": "Arreglo del manto (Sr-Nd)",
    "Show secondary εNd / εSr axes (Sr-Nd)":
        "Mostrar ejes secundarios εNd / εSr (Sr-Nd)",
    "NHRL — Northern Hemisphere Reference Line (Hart 1984)":
        "NHRL — Línea de Referencia del Hemisferio Norte (Hart 1984)",
    "Reference value (BSE ⁸⁷Sr/⁸⁶Sr, CHUR ¹⁴³Nd/¹⁴⁴Nd, ε = 0)":
        "Valor de referencia (BSE ⁸⁷Sr/⁸⁶Sr, CHUR ¹⁴³Nd/¹⁴⁴Nd, ε = 0)",
    "Compute initials & ε…": "Calcular iniciales y ε…",
    "Initial ratios & epsilon": "Razones iniciales y épsilon",
    "Against SiO₂": "Contra SiO₂",
    "Vertical axis:": "Eje vertical:",
    "Isotope ratio  vs  SiO₂": "Razón isotópica  vs  SiO₂",
    "<i>SiO₂ is read from the Isotopes sheet; where it is blank or "
    "absent, from the Data sheet by Sample_Name.</i>":
        "<i>El SiO₂ se lee de la hoja de isótopos; donde está vacío o "
        "falta, de la hoja Data por Sample_Name.</i>",
    "Any isotope ratio or δ / ε / γ column of the sheet, plus εNd and "
    "εSr from the Sr-Nd inputs; with the age correction on, the initial "
    "ratios and ε at the age too.":
        "Cualquier razón isotópica o columna δ / ε / γ de la hoja, más "
        "εNd y εSr de los datos de Sr-Nd; con la corrección por edad, "
        "también las razones iniciales y ε a esa edad.",
    "An isotope ratio, δ value or ε against silica, to read isotopic "
    "change with differentiation — a rise of ⁸⁷Sr/⁸⁶Sr or fall of εNd "
    "with SiO₂ points to crustal assimilation (AFC), a flat trend to "
    "closed-system fractional crystallisation. Turn on the age correction "
    "for initial ratios and ε at the age.":
        "Una razón isotópica, valor δ o ε contra la sílice, para leer el "
        "cambio isotópico con la diferenciación: si ⁸⁷Sr/⁸⁶Sr sube o εNd "
        "baja con el SiO₂, apunta a asimilación cortical (AFC); una "
        "tendencia plana, a cristalización fraccionada en sistema "
        "cerrado. Activa la corrección por edad para las razones "
        "iniciales y ε a esa edad.",
    "Classical mantle-source diagram with the six end-member reservoirs "
    "(Zindler & Hart 1986; Hofmann 2003) and the mantle array. Toggle the "
    "age-correction box to plot the initial ratios and compute εNd / εSr "
    "at the chosen age.":
        "Diagrama clásico de fuentes del manto con los seis reservorios "
        "extremos (Zindler & Hart 1986; Hofmann 2003) y el arreglo del "
        "manto. Activa la corrección por edad para graficar las razones "
        "iniciales y calcular εNd / εSr a la edad elegida.",
    "Classical Pb-Pb isochron-style diagram. Useful for identifying the "
    "contribution of upper crust vs lower crust/mantle reservoirs.":
        "Diagrama Pb-Pb clásico, tipo isócrona. Sirve para distinguir la "
        "contribución de la corteza superior frente a la inferior o el "
        "manto.",
    "²⁰⁶Pb/²⁰⁴Pb vs ²⁰⁸Pb/²⁰⁴Pb diagram with the Northern Hemisphere "
    "Reference Line (NHRL; Hart 1984) shown as a dashed reference.":
        "Diagrama ²⁰⁶Pb/²⁰⁴Pb vs ²⁰⁸Pb/²⁰⁴Pb con la Línea de Referencia "
        "del Hemisferio Norte (NHRL; Hart 1984) punteada.",
    "Load a dataset (Data → Import) to plot isotope diagrams.":
        "Carga datos (Datos → Importar) para graficar isótopos.",
    "Load a dataset before computing.": "Carga datos antes de calcular.",
    "Pick the ⁸⁷Sr/⁸⁶Sr and ¹⁴³Nd/¹⁴⁴Nd columns in the controls panel.\n\n"
    "Expected column names include '87Sr/86Sr', 'Sr87/86Sr', "
    "'143Nd/144Nd', etc.":
        "Elige las columnas ⁸⁷Sr/⁸⁶Sr y ¹⁴³Nd/¹⁴⁴Nd en el panel de "
        "controles.\n\nNombres esperados: '87Sr/86Sr', 'Sr87/86Sr', "
        "'143Nd/144Nd', etc.",
    "B.I.R.D.S could not find the columns needed to compute the initial "
    "ratios. Check that the Sr-Nd columns and the parent ratios "
    "(87Rb/86Sr & 147Sm/144Nd — or Rb / Sr / Sm / Nd concentrations) are "
    "present.":
        "B.I.R.D.S no encontró las columnas para calcular las razones "
        "iniciales. Revisa que estén las columnas de Sr-Nd y las razones "
        "padre (87Rb/86Sr y 147Sm/144Nd — o las concentraciones de Rb / "
        "Sr / Sm / Nd).",
    "No SiO₂ found: fill the SiO2 column of the Isotopes sheet, or import "
    "a Data sheet with SiO2 and matching Sample_Name values.":
        "No se encontró SiO₂: llena la columna SiO2 de la hoja de "
        "isótopos o importa una hoja Data con SiO2 y los mismos "
        "Sample_Name.",
    "{plotted} of {total} samples have both SiO₂ and {label}.":
        "{plotted} de {total} muestras tienen SiO₂ y {label}.",

    # ------------------------------------------------------------------
    # Norm
    # ------------------------------------------------------------------
    "Norm — CIPW mineralogy": "Norma — mineralogía CIPW",
    "Normative mineralogy (CIPW)": "Mineralogía normativa (CIPW)",
    "Compute the CIPW norm of every sample with one of three published "
    "algorithms. Results can be auto-filled into the dataset (so diagrams "
    "like Barker An-Ab-Or, Haplogranite Q-Ab-Or and the Irvine-Baragar "
    "boundary pick them up) and exported as a multi-sheet XLSX report.":
        "Calcula la norma CIPW de cada muestra con uno de tres algoritmos "
        "publicados. Los resultados pueden agregarse a los datos y "
        "exportarse como reporte XLSX de varias hojas.",
    "Compute CIPW norm": "Calcular la norma CIPW",
    "Auto-fill normative columns into the dataset":
        "Agregar las columnas normativas a los datos",
    "When ON, B.I.R.D.S adds the <code>norm_*</code> columns to the "
    "loaded dataset, so the normative minerals can be picked in the "
    "Bivariate view and go into the statistics and the saved data. The "
    "normative diagrams — Barker An-Ab-Or, Haplogranite Ab-Or-Q, Frost "
    "FSSI — do not need them: they compute the norm themselves from the "
    "majors in use.":
        "Activado, B.I.R.D.S agrega las columnas <code>norm_*</code> a "
        "los datos, para elegir los minerales normativos en Bivariados y "
        "llevarlos a la estadística y a los datos guardados. Los "
        "diagramas normativos — Barker An-Ab-Or, haplogranito Ab-Or-Q, "
        "Frost FSSI — no los necesitan: calculan la norma con los "
        "mayores en uso.",
    "Export XLSX report…": "Exportar reporte XLSX…",
    "Export CIPW report": "Exportar el reporte CIPW",
    "CIPW error": "Error en la CIPW",
    "Hide minerals below:": "Ocultar minerales por debajo de:",
    "Mineral table": "Tabla de minerales",
    "Summary": "Resumen",
    "Bar plot": "Gráfico de barras",
    "Stacked bar": "Barras apiladas",
    "Click 'Compute CIPW norm' to run the classical norm on the loaded "
    "dataset.":
        "Haz clic en 'Calcular la norma CIPW' para calcular la norma "
        "clásica de los datos cargados.",
    "Compute the CIPW norm first (button on the left).":
        "Calcula primero la norma CIPW (botón a la izquierda).",
    "Load a dataset (Data → Import) before computing CIPW.":
        "Carga datos (Datos → Importar) antes de calcular la CIPW.",
    "CIPW report written to:\n{path}": "Reporte CIPW guardado en:\n{path}",

    # ------------------------------------------------------------------
    # Map
    # ------------------------------------------------------------------
    "Map — sample locations and kriging":
        "Mapa — ubicación de muestras y kriging",
    "Sample locations": "Ubicación de las muestras",
    "Geographic distribution of the imported samples, coloured by group "
    "(Edit plot → Group columns).":
        "Distribución geográfica de las muestras, coloreadas por grupo "
        "(Editar gráfico → columnas de agrupación).",
    "Geographic distribution of the imported samples. Each marker is "
    "coloured by group (Edit plot → Group columns).":
        "Distribución geográfica de las muestras. Cada símbolo se colorea "
        "por grupo (Editar gráfico → columnas de agrupación).",
    "Coordinate columns": "Columnas de coordenadas",
    "Latitude (°):": "Latitud (°):",
    "Longitude (°):": "Longitud (°):",
    "Latitude column:": "Columna de latitud:",
    "Longitude column:": "Columna de longitud:",
    "Easting (m):": "Este (m):",
    "Northing (m):": "Norte (m):",
    "Zone:": "Zona:",
    "Hem.:": "Hem.:",
    "MGRS column:": "Columna MGRS:",
    "Strings like 19°25'57\"N or '19 25 57 N' are auto-parsed.":
        "Textos como 19°25'57\"N o '19 25 57 N' se leen solos.",
    "Strings like '19.42N' or '99.13W'.": "Textos como '19.42N' o '99.13W'.",
    "Strings like '14QMG5780012345'.": "Textos como '14QMG5780012345'.",
    "⚠ 'mgrs' package not installed — parsing disabled.":
        "⚠ El paquete 'mgrs' no está instalado — lectura desactivada.",
    "ℹ pyproj not installed — using built-in fallback (~1 m accuracy, "
    "still good for sample maps).":
        "ℹ pyproj no está instalado — se usa el cálculo propio (~1 m de "
        "precisión, suficiente para mapas de muestras).",
    "Decimal degrees (e.g. 19.4326, -99.1332)":
        "Grados decimales (p. ej. 19.4326, -99.1332)",
    "Decimal with N/S/E/W suffix (e.g. 19.42N)":
        "Decimales con sufijo N/S/E/W (p. ej. 19.42N)",
    "DMS strings (e.g. 19°25'57\"N)": "Grados, minutos, segundos (p. ej. 19°25'57\"N)",
    "MGRS grid (e.g. 14QMG5780012345)": "Cuadrícula MGRS (p. ej. 14QMG5780012345)",
    "Spatial analysis — ordinary kriging": "Análisis espacial — kriging ordinario",
    "Variable:": "Variable:",
    "The numeric column to interpolate. Coordinate columns are left out "
    "of the list.":
        "La columna numérica a interpolar. Las coordenadas no aparecen en "
        "la lista.",
    "Transform:": "Transformación:",
    "Logarithm — concentrations": "Logaritmo — concentraciones",
    "None — krige the values as they are":
        "Ninguna — interpolar los valores tal cual",
    "Concentrations are skewed and cannot go below zero, so they are "
    "kriged as ln(value) and brought back as the median estimate. Values "
    "at or below zero are left out. Use None for a variable that can be "
    "negative, such as an isotope ratio in epsilon units.":
        "Las concentraciones son asimétricas y no pueden ser negativas, "
        "así que se interpolan como ln(valor) y se regresan como la "
        "estimación de la mediana. Los valores ≤ 0 se omiten. Usa "
        "Ninguna para una variable que puede ser negativa, como una "
        "razón isotópica en unidades épsilon.",
    "Groups:": "Grupos:",
    "Each group on its own": "Cada grupo por separado",
    "All groups pooled": "Todos los grupos juntos",
    "Samples from two units — a pluton and its host, two lava sequences — "
    "are not one random field, and kriging across the contact draws a "
    "gradient that is not there. Pool them only when the groups are not "
    "separate bodies.":
        "Las muestras de dos unidades — un plutón y su encajonante, dos "
        "secuencias de lavas — no son un mismo campo aleatorio, y el "
        "kriging a través del contacto dibuja un gradiente que no existe. "
        "Júntalas solo si los grupos no son cuerpos distintos.",
    "Variogram model:": "Modelo de variograma:",
    "Spherical": "Esférico",
    "Exponential": "Exponencial",
    "Gaussian": "Gaussiano",
    "Shape of the variogram model fitted to every group. The range is "
    "the effective one, where the model reaches 95 % of its sill.":
        "Forma del modelo de variograma ajustado a cada grupo. El alcance "
        "es el efectivo, donde el modelo llega al 95 % de su meseta.",
    "Lag classes:": "Clases de distancia:",
    "Distance classes of the experimental variogram. Auto aims for about "
    "30 pairs of samples in each.":
        "Clases de distancia del variograma experimental. Auto busca unos "
        "30 pares de muestras en cada una.",
    "Maximum lag:": "Distancia máxima:",
    "Longest distance the variogram is computed to. Auto is half the "
    "largest distance between two samples.":
        "Distancia hasta la que se calcula el variograma. Auto es la "
        "mitad de la mayor distancia entre dos muestras.",
    "Variogram parameters": "Parámetros del variograma",
    "Group:": "Grupo:",
    "The group whose parameters are shown below. The list fills once the "
    "map has been updated with a variable chosen.":
        "El grupo cuyos parámetros se muestran abajo. La lista se llena "
        "al actualizar el mapa con una variable elegida.",
    "Fit automatically": "Ajustar automáticamente",
    "Untick to set nugget, sill and range by hand for this group, "
    "starting from the fitted values.":
        "Desmarca para fijar a mano la pepita, la meseta y el alcance de "
        "este grupo, a partir de los valores ajustados.",
    "Nugget:": "Pepita:",
    "Sill:": "Meseta:",
    "Range:": "Alcance:",
    "Grid cells across:": "Celdas a lo ancho:",
    "Cells along the longer side of the frame. More cells, a smoother "
    "picture and a slower update.":
        "Celdas en el lado más largo del marco. Más celdas, imagen más "
        "suave y actualización más lenta.",
    "Clip to each group's sample hull":
        "Recortar a la envolvente de cada grupo",
    "Beyond the outermost samples kriging only extrapolates, drifting "
    "back to the mean. Clipped, the surface shows only where there are "
    "data around it.":
        "Más allá de las muestras extremas el kriging solo extrapola y "
        "regresa a la media. Recortada, la superficie se muestra solo "
        "donde hay datos alrededor.",
    "Hull buffer:": "Margen de la envolvente:",
    "Let the clipped surface run this far past the hull.":
        "Dejar que la superficie recortada pase esta distancia más allá "
        "de la envolvente.",
    "Contour lines on the estimate": "Curvas de nivel sobre la estimación",
    "Export grid for a GIS (.asc)…": "Exportar la malla para un SIG (.asc)…",
    "Export kriged grid": "Exportar la malla interpolada",
    "Export grid": "Exportar la malla",
    "Write the kriged estimate and its standard deviation as ESRI ASCII "
    "grids in WGS-84 degrees, one pair per group, with a .prj each and a "
    "text file describing them. QGIS and ArcGIS open them directly.":
        "Guardar la estimación y su desviación estándar como mallas ESRI "
        "ASCII en grados WGS-84, un par por grupo, con su .prj y un "
        "archivo de texto que las describe. QGIS y ArcGIS las abren "
        "directamente.",
    "Choose a variable to krige (Spatial analysis → Variable).":
        "Elige una variable para interpolar (Análisis espacial → "
        "Variable).",
    "Nothing has been kriged yet: choose a variable, and check the "
    "summary under the Kriged estimate tab.":
        "Aún no se ha interpolado nada: elige una variable y revisa el "
        "resumen en la pestaña de la estimación.",
    "Markers": "Símbolos",
    "Size:": "Tamaño:",
    "Opacity:": "Opacidad:",
    "Black outline around markers": "Contorno negro en los símbolos",
    "Colour by the analysed variable": "Colorear por la variable analizada",
    "On the Samples tab, colour each marker by its value of the variable "
    "chosen under Spatial analysis instead of by group. Samples without a "
    "value are drawn hollow.":
        "En la pestaña de muestras, colorear cada símbolo por su valor de "
        "la variable elegida en Análisis espacial, en vez de por grupo. "
        "Las muestras sin valor se dibujan huecas.",
    "Map extent": "Extensión del mapa",
    "Auto-fit to samples": "Ajustar a las muestras",
    "Off: keep the frame as it is now — zoomed or panned — when the map "
    "is updated. The kriging grid covers that frame.":
        "Desactivado: al actualizar el mapa se conserva el marco actual, "
        "con su zoom o desplazamiento. La malla de kriging cubre ese "
        "marco.",
    "Padding around data:": "Margen alrededor de los datos:",
    "Show lat/lon grid": "Mostrar la cuadrícula lat/lon",
    "Show north arrow": "Mostrar la flecha del norte",
    "Show scale bar": "Mostrar la barra de escala",
    "Scale bar length:": "Longitud de la barra de escala:",
    "Auto length — updates live on zoom / pan":
        "Longitud automática — cambia con el zoom y el desplazamiento",
    "ESRI ASCII grid (*.asc)": "Malla ESRI ASCII (*.asc)",
    "Load a dataset (Data → Import) to plot a map.":
        "Carga datos (Datos → Importar) para graficar un mapa.",
    "Load a dataset first.": "Carga datos primero.",

    # ------------------------------------------------------------------
    # Statistics
    # ------------------------------------------------------------------
    "Statistics and Anomalies": "Estadística y anomalías",
    "Descriptive stats, REE/HFSE anomalies, trace ratios, per-group "
    "summaries and correlation matrix — <i>hover ⓘ for the full list of "
    "indices.</i>":
        "Estadística descriptiva, anomalías de REE/HFSE, razones de "
        "trazas, resúmenes por grupo y matriz de correlación — <i>pasa "
        "el cursor por ⓘ para ver todos los índices.</i>",
    "Descriptive statistics, REE anomalies (Eu/Eu*, Ce/Ce*, Pr/Pr*, "
    "Gd/Gd*, Dy/Dy*, Y/Y*, Y/Ho), HFSE anomalies (Nb/Nb*, Ta/Ta*, Ti/Ti* "
    "— Pearce 2008; Nb/Nb*_V, Ta/Ta*_V — Verma 2015), normalised REE "
    "ratios, trace ratios (Zr/Hf, Nb/Ta, Dy/Yb, …), per-group summaries "
    "and the correlation matrix of every numeric column.":
        "Estadística descriptiva, anomalías de REE (Eu/Eu*, Ce/Ce*, "
        "Pr/Pr*, Gd/Gd*, Dy/Dy*, Y/Y*, Y/Ho), anomalías de HFSE (Nb/Nb*, "
        "Ta/Ta*, Ti/Ti* — Pearce 2008; Nb/Nb*_V, Ta/Ta*_V — Verma 2015), "
        "razones de REE normalizadas, razones de trazas (Zr/Hf, Nb/Ta, "
        "Dy/Yb, …), resúmenes por grupo y la matriz de correlación de "
        "todas las columnas numéricas.",
    "Load a dataset (Data → Import) and reopen this view to compute "
    "statistics.":
        "Carga datos (Datos → Importar) y vuelve a abrir esta vista para "
        "calcular la estadística.",
    "Descriptive ({n} variables)": "Descriptiva ({n} variables)",
    "By group ({n} groups)": "Por grupo ({n} grupos)",
    " – set in Edit plot": " – se fija en Editar gráfico",
    "Paper table ({n} variables)": "Tabla para artículo ({n} variables)",
    "Anomalies & ratios ({n} indices)": "Anomalías y razones ({n} índices)",
    "Trace ratios ({n} ratios)": "Razones de trazas ({n} razones)",
    "Correlation ({n}×{n})": "Correlación ({n}×{n})",
    "Descriptive": "Descriptiva",
    "By group": "Por grupo",
    "Paper table": "Tabla para artículo",
    "Anomalies & ratios": "Anomalías y razones",
    "Trace-element ratios": "Razones de elementos traza",
    "Correlation matrix": "Matriz de correlación",
    "Tectonic discrimination": "Discriminación tectónica",
    "Plots": "Gráficos",
    "Group means with 1σ, rounded so the uncertainty carries two "
    "significant figures — the convention journals expect.  Columns "
    "follow your group order from <b>Data → Edit plot</b>; cells read "
    "<i>n.d.</i> when nothing was measured, and carry an explicit "
    "<i>(n=…)</i> when that variable has fewer analyses than the group.":
        "Medias de grupo con 1σ, redondeadas para que la incertidumbre "
        "lleve dos cifras significativas, como piden las revistas. Las "
        "columnas siguen el orden de grupos de <b>Datos → Editar "
        "gráfico</b>; una celda dice <i>n.d.</i> si nada se midió, y "
        "lleva <i>(n=…)</i> cuando esa variable tiene menos análisis que "
        "el grupo.",
    "<b>Variables to include</b>": "<b>Variables a incluir</b>",
    "Majors": "Mayores",
    "Tick only the major-element oxides.":
        "Marcar solo los óxidos de elementos mayores.",
    "Range [min–max]": "Intervalo [mín–máx]",
    "Add each group's minimum and maximum after the mean, as [min–max], "
    "quoted to the mean's decimals.":
        "Agregar el mínimo y el máximo de cada grupo después de la media, "
        "como [mín–máx], con los decimales de la media.",
    "Copy / save as:": "Copiar / guardar como:",
    "Tab-separated (Word / Excel)": "Separado por tabuladores (Word / Excel)",
    "Nothing to copy — tick at least one variable.":
        "Nada que copiar — marca al menos una variable.",
    "Nothing to save — tick at least one variable.":
        "Nada que guardar — marca al menos una variable.",
    "Save paper table": "Guardar la tabla para artículo",
    "Table copied to the clipboard as {label}.":
        "Tabla copiada al portapapeles como {label}.",
    "Saved to {name}.": "Guardado en {name}.",
    "Split by plot groups": "Separar por los grupos del gráfico",
    "<b>Split by plot groups</b>": "<b>Separar por los grupos del gráfico</b>",
    "<b>Colour key:</b>": "<b>Clave de colores:</b>",
    "Positive anomaly — value > 1.05 (X/X*) or > 32 (Y/Ho)":
        "Anomalía positiva — valor > 1.05 (X/X*) o > 32 (Y/Ho)",
    "Negative anomaly — value < 0.95 (X/X*) or < 24 (Y/Ho)":
        "Anomalía negativa — valor < 0.95 (X/X*) o < 24 (Y/Ho)",
    "No significant anomaly (≈ chondritic / PM)":
        "Sin anomalía significativa (≈ condrítica / MP)",
    "Set a grouping column first in Data → Edit plot.":
        "Fija primero una columna de agrupación en Datos → Editar "
        "gráfico.",
    "Use the grouping set in Data → Edit plot, with the same colours the "
    "diagrams use. Applies to the histogram, ECDF and Q-Q plots; box, "
    "violin, bar and pie already split by the 'Group by' column above.":
        "Usar la agrupación de Datos → Editar gráfico, con los colores de "
        "los diagramas. Se aplica al histograma, la ECDF y el gráfico "
        "Q-Q; caja, violín, barras y pastel ya se separan por la columna "
        "'Agrupar por' de arriba.",
    "Tick the elements / columns to include in the matrix. Use the "
    "category checkboxes to toggle groups at once.":
        "Marca los elementos o columnas de la matriz. Usa las casillas de "
        "categoría para marcar grupos completos.",
    "Compute the matrix over all samples, over one group, or side by "
    "side for every group. The grouping is the one set in Data → Edit "
    "plot.":
        "Calcular la matriz con todas las muestras, con un grupo, o un "
        "grupo junto a otro. La agrupación es la de Datos → Editar "
        "gráfico.",
    "Pearson (linear)": "Pearson (lineal)",
    "Spearman (rank)": "Spearman (rangos)",
    "Kendall (rank)": "Kendall (rangos)",
    "All samples (pooled)": "Todas las muestras (juntas)",
    "One panel per group": "Un panel por grupo",
    "Tick the bivariate ratios and discriminant functions to compute. "
    "Click <b>Compute</b> to populate the table — the results are bundled "
    "into the Save File report alongside the descriptive statistics.":
        "Marca las razones bivariadas y las funciones discriminantes a "
        "calcular. Haz clic en <b>Calcular</b> para llenar la tabla; los "
        "resultados van al reporte junto con la estadística descriptiva.",
    "Compute selected": "Calcular lo marcado",
    "Nothing selected. Tick at least one discriminator first.":
        "Nada marcado. Marca al menos un discriminante.",
    "No discriminator computed yet. Tick entries on the left and click "
    "'Compute selected'.":
        "Aún no se calcula ningún discriminante. Marca entradas a la "
        "izquierda y haz clic en 'Calcular lo marcado'.",
    "Run the computation to see a summary.":
        "Haz el cálculo para ver un resumen.",
    "Nothing computed": "Nada calculado",
    "<b>Plot type</b>": "<b>Tipo de gráfico</b>",
    "<b>Variable</b>": "<b>Variable</b>",
    "<b>Group by</b>": "<b>Agrupar por</b>",
    "<b>Bins</b>": "<b>Intervalos</b>",
    "Histogram (+ KDE)": "Histograma (+ KDE)",
    "Box plot by group": "Diagrama de caja por grupo",
    "Empirical CDF": "Función de distribución empírica",
    "Q-Q plot (normality)": "Gráfico Q-Q (normalidad)",
    "Bar chart (counts)": "Gráfico de barras (conteos)",
    "Pie chart": "Gráfico de pastel",
    "One bar per group (mean)": "Una barra por grupo (media)",
    "One bar per sample": "Una barra por muestra",
    "No split — all samples": "Sin separar — todas las muestras",
    "Overlay KDE curve": "Superponer la curva KDE",
    "Log-transform values (ln)": "Transformar los valores (ln)",
    "Apply natural log before binning.  Useful for trace elements with a "
    "wide dynamic range (Cr, Ni, Pb, U…).":
        "Aplicar el logaritmo natural antes de agrupar. Útil para trazas "
        "con un intervalo amplio (Cr, Ni, Pb, U…).",
    "Aggregation:": "Agregación:",
    "Type:": "Tipo:",
    "Mode:": "Modo:",
    "Save statistics output": "Guardar la salida estadística",
    "Save file – Statistics & Anomalies": "Guardar archivo – Estadística y anomalías",
    "Save the statistical analysis output (descriptive statistics, "
    "Eu/Eu* and Ce/Ce* anomalies, selected trace-element ratios) "
    "together with the original samples imported into B.I.R.D.S. "
    "Pre-processed analyses (100 % adjusted, Fe partitioned) and CIPW "
    "normative mineralogy can also be bundled when they have been "
    "computed.":
        "Guardar la salida estadística (estadística descriptiva, "
        "anomalías Eu/Eu* y Ce/Ce*, razones de trazas elegidas) junto con "
        "las muestras importadas en B.I.R.D.S. También pueden incluirse "
        "los análisis preprocesados (ajuste al 100 %, Fe repartido) y la "
        "mineralogía normativa CIPW, si se calcularon.",
    "Select at least one section to include.":
        "Elige al menos una sección para incluir.",
    "Save file": "Guardar archivo",
    "Integration with other views": "Relación con otras vistas",
    "<i>Hover ⓘ for what this changes downstream.</i>":
        "<i>Pasa el cursor por ⓘ para ver qué cambia después.</i>",

    # ------------------------------------------------------------------
    # References, shortcuts, help
    # ------------------------------------------------------------------
    "References (APA 7th edition)": "Referencias (APA 7.ª edición)",
    "References — APA 7th edition": "Referencias — APA 7.ª edición",
    "Export references": "Exportar las referencias",
    "{n} entries, organised by category. Use Copy or Export to extract "
    "them for a manuscript.":
        "{n} referencias, organizadas por categoría. Usa Copiar o "
        "Exportar para llevarlas a un manuscrito.",

    # ------------------------------------------------------------------
    # The sample counter under each diagram
    # ------------------------------------------------------------------
    "No data loaded.": "No hay datos cargados.",
    "<b>n = {n}</b> plotted": "<b>n = {n}</b> graficadas",
    "{n} on some panels only": "{n} solo en algunos paneles",
    "{n} filtered": "{n} filtradas",
    "{n} hidden": "{n} ocultas",
    "{n} missing data": "{n} con datos faltantes",
    "{n} off the frame": "{n} fuera del marco",
    "— nothing to show; check the filters and required elements.":
        "— nada que mostrar; revisa los filtros y los elementos que pide "
        "el diagrama.",
    "(of {n} samples)": "(de {n} muestras)",
    "(of {n} sample)": "(de {n} muestra)",
    "How many samples reached this diagram — click a number to list "
    "them.\n• filtered — removed by an active filter (rock type, "
    "composition range)\n• hidden — group switched off in Data → Edit "
    "plot\n• missing data — the sample lacks one of the elements this "
    "diagram needs\n• on some panels only — on a figure of several "
    "panels, drawn on some but left off at least one":
        "Cuántas muestras llegaron a este diagrama — haz clic en un "
        "número para verlas.\n• filtradas — las quitó un filtro activo "
        "(tipo de roca, intervalo de composición)\n• ocultas — su grupo "
        "está apagado en Datos → Editar gráfico\n• con datos faltantes — "
        "a la muestra le falta un elemento que pide el diagrama\n• solo "
        "en algunos paneles — en una figura de varios paneles, se dibuja "
        "en unos pero no en todos",

    # ------------------------------------------------------------------
    # Status messages and dialogs built from names and numbers
    # ------------------------------------------------------------------
    "Opened session: {name}": "Sesión abierta: {name}",
    "Session saved: {name}": "Sesión guardada: {name}",
    "Could not save session:\n{exc}": "No se pudo guardar la sesión:\n{exc}",
    "Could not recover the auto-saved session:\n{exc}":
        "No se pudo recuperar la sesión guardada automáticamente:\n{exc}",
    "Auto-saved at {time}": "Guardado automático a las {time}",
    "Auto-save failed: {exc}": "Falló el guardado automático: {exc}",
    "You have unsaved changes. Save before you {action}?":
        "Hay cambios sin guardar. ¿Guardar antes de {action}?",
    "open another session": "abrir otra sesión",
    "start a new session": "empezar una sesión nueva",
    "Stopped waiting for {name}; nothing was changed.":
        "Se dejó de esperar a {name}; no se cambió nada.",
    "Loaded {what} from {name}": "Se cargaron {what} desde {name}",
    "Style preset saved: {name}": "Estilo guardado: {name}",
    "Loaded style '{name}' — {summary}": "Estilo '{name}' cargado — {summary}",
    "Saved statistics output to {path}":
        "Salida estadística guardada en {path}",
    "Exported plot to {name} ({w:.0f} × {h:.0f} mm)":
        "Gráfico exportado a {name} ({w:.0f} × {h:.0f} mm)",
    "Plot copied to the clipboard ({w} × {h} px, 300 dpi).":
        "Gráfico copiado al portapapeles ({w} × {h} px, 300 dpi).",
    "Plot style updated — {n} groups (by: {cols}); point size {size:g}, "
    "α {alpha:.2f}":
        "Estilo actualizado — {n} grupos (por: {cols}); tamaño de punto "
        "{size:g}, α {alpha:.2f}",
    "Detection-limit policy set to {label} (no cell carried a reported "
    "limit).":
        "Regla de límites de detección: {label} (ninguna celda traía un "
        "límite reportado).",
    "Pre-processed {n} samples: adjusted majors added as SiO2_adj, "
    "TiO2_adj, …, and now used by the diagrams. The analysed values are "
    "kept.":
        "Se preprocesaron {n} muestras: los mayores ajustados se "
        "agregaron como SiO2_adj, TiO2_adj, … y ahora los usan los "
        "diagramas. Los valores analizados se conservan.",
    "Plot error:\n{exc}": "Error al graficar:\n{exc}",
    "Could not read '{sheet}': {exc}.\nContinuing without it.":
        "No se pudo leer '{sheet}': {exc}.\nSe continúa sin ella.",

    # ------------------------------------------------------------------
    # Counts in status lines and tab titles
    # ------------------------------------------------------------------
    "{n} samples": "{n} muestras",
    "{n} isotope rows": "{n} filas de isótopos",
    "{n} petrography rows": "{n} filas de petrografía",
    "{n} below-detection values": "{n} valores bajo el límite de detección",
    "Reassigned {n} below-detection values — {label}.":
        "Se reasignaron {n} valores bajo el límite de detección — {label}.",
    "Reassigned {n} below-detection value — {label}.":
        "Se reasignó {n} valor bajo el límite de detección — {label}.",
    "none": "ninguna",
    "Auto-filled {n} groups from {cols}": "{n} grupos llenados desde {cols}",
    "Auto-filled {n} group from {cols}": "{n} grupo llenado desde {cols}",
    "Tectonic discrimination ({n})": "Discriminación tectónica ({n})",
    "{n} discriminators computed for {samples} samples.":
        "{n} discriminantes calculados para {samples} muestras.",
    "  •  {n} skipped (missing input columns).":
        "  •  {n} omitidos (faltan columnas).",
    " × {n} groups": " × {n} grupos",
    "{shown} of {total} rows shown": "{shown} de {total} filas",
    "{n} columns": "{n} columnas",
    "{n} calculated (green)": "{n} calculadas (verdes)",
    "{n} below-detection cells (amber)":
        "{n} celdas bajo el límite de detección (ámbar)",
    ", {n} of them calculated": ", {n} de ellas calculadas",
    "add row": "agregar fila",
    "close B.I.R.D.S": "cerrar B.I.R.D.S",

    # ------------------------------------------------------------------
    # Lists: symbols, journal sizes, layouts, sheets, sources
    # ------------------------------------------------------------------
    "Circle": "Círculo",
    "Square": "Cuadrado",
    "Triangle up": "Triángulo hacia arriba",
    "Triangle down": "Triángulo hacia abajo",
    "Triangle left": "Triángulo hacia la izquierda",
    "Triangle right": "Triángulo hacia la derecha",
    "Diamond": "Rombo",
    "Thin diamond": "Rombo delgado",
    "Star": "Estrella",
    "Plus": "Cruz (+)",
    "Cross": "Aspa (×)",
    "Pentagon": "Pentágono",
    "Hexagon": "Hexágono",
    "Hexagon (flat)": "Hexágono (plano)",
    "Octagon": "Octágono",
    "Elsevier — single column (90 mm)": "Elsevier — una columna (90 mm)",
    "Elsevier — 1.5 column (140 mm)": "Elsevier — 1.5 columnas (140 mm)",
    "Elsevier — double column (190 mm)": "Elsevier — dos columnas (190 mm)",
    "Nature — single column (89 mm)": "Nature — una columna (89 mm)",
    "Nature — double column (183 mm)": "Nature — dos columnas (183 mm)",
    "Springer — single column (84 mm)": "Springer — una columna (84 mm)",
    "Springer — double column (174 mm)": "Springer — dos columnas (174 mm)",
    "AGU / Wiley — single column (95 mm)": "AGU / Wiley — una columna (95 mm)",
    "AGU / Wiley — full width (190 mm)": "AGU / Wiley — ancho completo (190 mm)",
    "GSA Bulletin — single column (89 mm)": "GSA Bulletin — una columna (89 mm)",
    "GSA Bulletin — double column (186 mm)": "GSA Bulletin — dos columnas (186 mm)",
    "1 column": "1 columna",
    "2 columns": "2 columnas",
    "3 columns": "3 columnas",
    "4 columns": "4 columnas",
    "(none)": "(ninguna)",
    "Auto (near-square)": "Auto (casi cuadrada)",
    "Overlay groups on one axis": "Grupos superpuestos en un eje",
    "Strict X × Y matrix": "Matriz X × Y completa",
    "Violin plot by group": "Diagrama de violín por grupo",
    "Data (bulk)": "Datos (roca total)",
    "Petrography": "Petrografía",
    "File": "Archivo",
    "Samples:": "Muestras:",
    "UTM — Easting / Northing / Zone / Hemisphere":
        "UTM — Este / Norte / Zona / Hemisferio",
    "Use the same age for every sample":
        "Usar la misma edad para todas las muestras",
    "Use a column from the data": "Usar una columna de los datos",
    "(⁸⁷Sr/⁸⁶Sr)ᵢ (from the Sr-Nd inputs)":
        "(⁸⁷Sr/⁸⁶Sr)ᵢ (de los datos de Sr-Nd)",
    "(¹⁴³Nd/¹⁴⁴Nd)ᵢ (from the Sr-Nd inputs)":
        "(¹⁴³Nd/¹⁴⁴Nd)ᵢ (de los datos de Sr-Nd)",
    "εNd (from the Sr-Nd inputs)": "εNd (de los datos de Sr-Nd)",
    "εSr (from the Sr-Nd inputs)": "εSr (de los datos de Sr-Nd)",
    "vs SiO₂:  an isotope ratio or ε against silica":
        "vs SiO₂:  una razón isotópica o ε contra la sílice",
    "B.I.R.D.S — Broad Igneous Rocks · Diagrams & Statistics":
        "B.I.R.D.S — Broad Igneous Rocks · Diagramas y Estadística",
    "B.I.R.D.S — Broad Igneous Rocks · Diagrams & Statistics[*]":
        "B.I.R.D.S — Broad Igneous Rocks · Diagramas y Estadística[*]",
    "One matrix per group ({n})": "Una matriz por grupo ({n})",
    "Only: {name}": "Solo: {name}",
    "Replace <x with x/2 (recommended)": "Reemplazar <x por x/2 (recomendado)",
    "Replace <x with x/√2": "Reemplazar <x por x/√2",
    "Treat as missing (NaN)": "Tratar como faltante (NaN)",
    "No 100 % adjustment": "Sin ajuste al 100 %",
    "Anhydrous (volatile-free → 100 wt %)": "Anhidro (sin volátiles → 100 % en peso)",
    "Simple proportional → 100 wt %": "Proporcional simple → 100 % en peso",
    "Leave Fe₂O₃ / FeO unchanged": "Dejar Fe₂O₃ / FeO como están",
    "Fixed Fe₂O₃ / (Fe₂O₃+FeO) ratio": "Razón Fe₂O₃ / (Fe₂O₃+FeO) fija",
    "Original dataset (samples × elements)": "Datos originales (muestras × elementos)",
    "Pre-processed analyses (100 % adjusted + Fe partitioned)":
        "Análisis preprocesados (ajuste al 100 % + Fe repartido)",
    "CIPW normative mineralogy (per-sample wt % + classification)":
        "Mineralogía normativa CIPW (% en peso por muestra + clasificación)",
    "Descriptive statistics and paper table (mean ± 1SD), Mg# included":
        "Estadística descriptiva y tabla para artículo (media ± 1DE), con Mg#",
    "REE anomalies (Eu/Eu*, Ce/Ce*) per sample":
        "Anomalías de REE (Eu/Eu*, Ce/Ce*) por muestra",
    "Trace-element ratios (La/Yb, Zr/Y, …), Mg# and alteration indices per sample":
        "Razones de elementos traza (La/Yb, Zr/Y, …), Mg# e índices de "
        "alteración por muestra",
    "Tectonic-discrimination results (whatever is ticked in the Statistics view)":
        "Resultados de discriminación tectónica (lo marcado en Estadística)",
    "Excel workbook (.xlsx) — one sheet per section":
        "Libro de Excel (.xlsx) — una hoja por sección",
    "CSV (.csv) — sections concatenated with headers":
        "CSV (.csv) — secciones seguidas, con encabezados",
    # Keyboard shortcuts and About
    "Session": "Sesión",
    "Data": "Datos",
    "Compute": "Cálculo",
    "Import data…": "Importar datos…",
    "Undo last change": "Deshacer el último cambio",
    "Redo": "Rehacer",
    "CIPW norm…": "Norma CIPW…",
    "Update plot (active view)": "Actualizar el gráfico (vista activa)",
    "<p>Broad Igneous Rocks — Diagrams &amp; Statistics</p><p>Implements "
    "classification, bivariate, spider and multidimensional tectonic "
    "discrimination diagrams from Rollinson &amp; Pease (2021), Pearce "
    "(2008), Verma and co-authors (2006-2017) and Yang et al. (2019).</p>"
    "<p><i>Version {version}</i></p>":
        "<p>Broad Igneous Rocks — Diagramas y Estadística</p><p>Reúne "
        "diagramas de clasificación, bivariados, spider y de "
        "discriminación tectónica multidimensional de Rollinson &amp; "
        "Pease (2021), Pearce (2008), Verma y coautores (2006-2017) y "
        "Yang et al. (2019).</p><p><i>Versión {version}</i></p>",
    "<b>No below-detection values were found</b> in this dataset, so "
    "there is nothing to reassign.":
        "<b>No se encontraron valores bajo el límite de detección</b> en "
        "estos datos, así que no hay nada que reasignar.",
    "<b>{sheet}</b> — {flagged} flagged ({limit} with a reported limit, "
    "{textual} textual)":
        "<b>{sheet}</b> — {flagged} marcados ({limit} con límite "
        "reportado, {textual} de texto)",
    "Currently applied: <b>{policy}</b>": "Regla actual: <b>{policy}</b>",
    # The rock-type and SiO₂ filters' status lines
    " ({blank} blank kept)": " ({blank} vacías conservadas)",
    "<b>{family}</b> samples — <b>{kept}</b> kept, <b>{dropped}</b> "
    "dropped{blank_note}.  Column: {column}.":
        "Muestras <b>{family}</b> — <b>{kept}</b> conservadas, "
        "<b>{dropped}</b> descartadas{blank_note}. Columna: {column}.",
    "<b>Rock_Type:</b> {family} — <b>{kept}</b> kept, <b>{dropped}</b> "
    "dropped{blank_note}.  Column: {column}.":
        "<b>Rock_Type:</b> {family} — <b>{kept}</b> conservadas, "
        "<b>{dropped}</b> descartadas{blank_note}. Columna: {column}.",
    "<b>Filter:</b> {target} ({range}) — <b>{kept}</b> kept, "
    "<b>{dropped}</b> dropped.  Using {source}.":
        "<b>Filtro:</b> {target} ({range}) — <b>{kept}</b> conservadas, "
        "<b>{dropped}</b> descartadas. Se usa {source}.",
    "<b>Filter disabled.</b> Target was: {target}.  Untick 'Auto-filter' "
    "above to ignore SiO₂ range.":
        "<b>Filtro desactivado.</b> El intervalo era: {target}. Desmarca "
        "el filtro de arriba para ignorar el intervalo de SiO₂.",
    "SiO₂ (adjusted)": "SiO₂ (ajustado)",
    "SiO₂ (raw — run Pre-process for better fit)":
        "SiO₂ (sin ajustar — ejecuta Preprocesar mayores para un mejor "
        "ajuste)",
    "acid": "ácidas",
    "basic": "básicas",
    "ultrabasic": "ultrabásicas",
    "intermediate": "intermedias",
    # Axis limits and the text in the plot
    "Axes, grid and text in the plot":
        "Ejes, cuadrícula y texto del gráfico",
    "Background:": "Fondo:",
    "White, without grid": "Blanco, sin cuadrícula",
    "A white background with no grid lines -- on a triangle, without its "
    "10 % lines.  The diagram's own fields and reference lines stay.":
        "Fondo blanco sin líneas de cuadrícula (en un triángulo, sin sus "
        "líneas cada 10 %). Los campos y líneas de referencia del propio "
        "diagrama se conservan.",
    "Ticks:": "Marcas (ticks):",
    "As the diagram draws them": "Como las dibuja el diagrama",
    "Major only": "Solo mayores",
    "Minor only": "Solo menores",
    "Major and minor": "Mayores y menores",
    "Which tick marks the X and Y axes carry.  The numbers stay on the "
    "major ticks.  An axis of names -- a spider diagram's elements, a box "
    "plot's categories -- keeps its own; a triangle has none.":
        "Qué marcas llevan los ejes X e Y. Los números siguen en las marcas "
        "mayores. Un eje de nombres (los elementos de un diagrama spider, "
        "las categorías de un diagrama de caja) conserva las suyas; un "
        "triángulo no tiene.",
    "Text in the plot:": "Texto en el gráfico:",
    "Auto ({size} pt)": "Auto ({size} pt)",
    "Size of the text drawn inside the diagram -- field and line names, "
    "notes, your annotations.  It is the size of the commonest of them "
    "(on a classification diagram, the field names); the others keep "
    "their proportion to it.  The axis titles, ticks and legend have "
    "their own font sizes.  Auto: as the diagram draws it.":
        "Tamaño del texto dibujado dentro del diagrama: nombres de campos "
        "y de líneas, notas, tus anotaciones. Es el tamaño del más "
        "frecuente de ellos (en un diagrama de clasificación, los nombres "
        "de los campos); los demás guardan su proporción. Los títulos de "
        "los ejes, las marcas y la leyenda tienen su propio tamaño. Auto: "
        "como lo dibuja el diagrama.",
    "Each panel of this diagram has its own axes, and its own limits.":
        "Cada panel de este diagrama tiene sus propios ejes y sus propios "
        "límites.",
    "Panel:": "Panel:",
    "Panel {n}": "Panel {n}",
    "X from:": "X de:",
    "Y from:": "Y de:",
    "to": "a",
    "Reset limits": "Restablecer límites",
    "Back to the diagram's own limits.":
        "Vuelve a los límites propios del diagrama.",
    "Empty: the diagram's own limit (shown in grey).":
        "Vacío: el límite propio del diagrama (en gris).",
    "This diagram has no X-Y axes to limit: a triangle is drawn whole.":
        "Este diagrama no tiene ejes X-Y que limitar: un triángulo se "
        "dibuja completo.",
    "The X axis of this diagram is a list of names; choose them above.":
        "El eje X de este diagrama es una lista de nombres; elígelos "
        "arriba.",
    "X is logarithmic: its limits must be above 0.":
        "X es logarítmico: sus límites deben ser mayores que 0.",
    "Y is logarithmic: its limits must be above 0.":
        "Y es logarítmico: sus límites deben ser mayores que 0.",
    "X: the minimum must be below the maximum.":
        "X: el mínimo debe ser menor que el máximo.",
    "Y: the minimum must be below the maximum.":
        "Y: el mínimo debe ser menor que el máximo.",
    # Line by coordinates
    "Line by coordinates…": "Línea por coordenadas…",
    "Line by coordinates": "Línea por coordenadas",
    "Draw a line or an arrow between two points you type, in the "
    "diagram's own coordinates (on a triangle, the proportions of its "
    "apices).":
        "Dibuja una línea o una flecha entre dos puntos que escribes, en "
        "las coordenadas del propio diagrama (en un triángulo, las "
        "proporciones de sus vértices).",
    "This plot has no coordinates to type a line in.":
        "Este gráfico no tiene coordenadas en las que escribir una línea.",
    "Draw the diagram first, on a single plot: annotations are not drawn "
    "on a plot split by group.":
        "Dibuja primero el diagrama, en un solo gráfico: las anotaciones "
        "no se dibujan en un gráfico dividido por grupos.",
    "Draw:": "Dibujar:",
    "Coordinates": "Coordenadas",
    "Look": "Aspecto",
    "Colour:": "Color:",
    "Arrow label:": "Etiqueta de la flecha:",
    "optional, at the tail": "opcional, en la cola",
    "Start": "Inicio",
    "End": "Fin",
    "Solid": "Continua",
    "Dashed": "Discontinua",
    "Dotted": "Punteada",
    "Dash-dot": "Raya-punto",
    "Proportions of the three apices, normalised: 20 / 30 / 50 and "
    "0.2 / 0.3 / 0.5 are the same point.":
        "Proporciones de los tres vértices, normalizadas: 20 / 30 / 50 y "
        "0.2 / 0.3 / 0.5 son el mismo punto.",
    "Modal proportions, normalised; one of Q and F must be 0.":
        "Proporciones modales, normalizadas; Q o F debe ser 0.",
    "Pick the element; the value is on the diagram's Y axis.":
        "Elige el elemento; el valor va en el eje Y del diagrama.",
    "{name}: type a number.": "{name}: escribe un número.",
    "The two ends are the same point.":
        "Los dos extremos son el mismo punto.",
    "One value is needed for each coordinate.":
        "Hace falta un valor para cada coordenada.",
    "Every coordinate must be a number.":
        "Cada coordenada debe ser un número.",
    "Proportions cannot be negative.":
        "Las proporciones no pueden ser negativas.",
    "The three proportions add up to nothing.":
        "Las tres proporciones suman cero.",
    "The four proportions add up to nothing.":
        "Las cuatro proporciones suman cero.",
    "A rock cannot carry both quartz and a feldspathoid: one of Q and F "
    "must be 0.":
        "Una roca no puede tener a la vez cuarzo y un feldespatoide: Q o "
        "F debe ser 0.",
    "Choose colour": "Elegir color",
    # Statistics By group / Paper table, axis numbers, sheet styles
    'Alteration indices': 'Índices de alteración',
    'Anomalies': 'Anomalías',
    'Trace elements & others': 'Elementos traza y otros',
    'All variables': 'Todas las variables',
    'Chondrite-normalised REE': 'REE normalizadas a condrita',
    'Primitive-mantle-normalised (McDonough & Sun 1995)': 'Normalizadas al manto primitivo (McDonough & Sun 1995)',
    'CIPW norm (wt %)': 'Norma CIPW (% en peso)',
    'Show:': 'Mostrar:',
    "Which variables to summarise by group: all of them, the dataset's majors or traces, or one kind of calculated value -- trace-element ratios, anomalies, normalised concentrations, the CIPW norm.": 'Qué variables resumir por grupo: todas, los mayores o trazas de los datos, o un tipo de valor calculado (relaciones de elementos traza, anomalías, concentraciones normalizadas, la norma CIPW).',
    '± standard deviation': '± desviación estándar',
    'Give each mean with its ± 1 standard deviation.  Untick for the mean alone, still quoted to the decimals its standard deviation justifies.': 'Da cada media con su ± 1 desviación estándar. Desmarca para la media sola, con los decimales que justifica su desviación estándar.',
    'Axis numbers:': 'Números de los ejes:',
    "Size of the numbers along the axes (and of a spider diagram's element names).  Auto: as the diagram draws them.": 'Tamaño de los números de los ejes (y de los nombres de los elementos en un diagrama spider). Auto: como los dibuja el diagrama.',
    'Notation:': 'Notación:',
    'As the diagram writes them': 'Como los escribe el diagrama',
    'Decimal (0.1, 1, 10)': 'Decimal (0.1, 1, 10)',
    'Scientific (10⁻¹, 10⁰, 10¹)': 'Científica (10⁻¹, 10⁰, 10¹)',
    'How the axis numbers are written: in decimals (0.1, 1, 10, 100) or in scientific notation (10⁻¹, 10⁰, 10¹ on a logarithmic axis; 2×10³ on a linear one).  For the spider diagrams and every logarithmic axis.': 'Cómo se escriben los números de los ejes: en decimales (0.1, 1, 10, 100) o en notación científica (10⁻¹, 10⁰, 10¹ en un eje logarítmico; 2×10³ en uno lineal). Para los diagramas spider y todo eje logarítmico.',
    'Each sheet of the workbook has its own groups, colours and symbols: the Isotopes and Petrography tabs style the diagrams drawn from those sheets and leave the others as they are.': 'Cada hoja del libro tiene sus propios grupos, colores y símbolos: las pestañas Isótopos y Petrografía dan estilo a los diagramas de esas hojas y dejan las demás como están.',
    'Paper table (mean)': 'Tabla para artículo (media)',
    # The adjusted-majors note
    'anhydrous (volatile-free) to 100 wt %': 'anhidro (sin volátiles) al 100 % en peso',
    'proportionally to 100 wt %': 'proporcionalmente al 100 % en peso',
    'not rescaled': 'sin reescalar',
    'Fe₂O₃/FeO after Middlemost (1989)': 'Fe₂O₃/FeO según Middlemost (1989)',
    'Fe₂O₃/FeO after Le Maitre (1976)': 'Fe₂O₃/FeO según Le Maitre (1976)',
    'Fe₂O₃/(Fe₂O₃+FeO) fixed at {ratio:g}': 'Fe₂O₃/(Fe₂O₃+FeO) fijo en {ratio:g}',
    'Fe₂O₃/FeO as analysed': 'Fe₂O₃/FeO como se analizó',
    'settings not recorded': 'ajustes no registrados',
    "<span style='color:#1f4e99'><b>● Adjusted</b></span> — {how}. The analysed values are kept.": "<span style='color:#1f4e99'><b>● Ajustados</b></span> — {how}. Se conservan los valores analizados.",
    "<span style='color:#5b6478'><b>● As analysed.</b></span> Adjusted copies exist; tick to plot them.": "<span style='color:#5b6478'><b>● Como se analizaron.</b></span> Hay copias ajustadas; marca la casilla para graficarlas.",
    # Axis scale
    'Scale:': 'Escala:',
    'Linear': 'Lineal',
    'Linear or logarithmic (Log); Auto: as the diagram draws it.  The '
    "diagram's fields and lines keep their true course on the other "
    'scale; on a logarithmic axis the samples at or below 0 fall off the '
    'frame and are counted so.  An axis with a second scale (the ε of the '
    'Sr-Nd diagram) keeps its own.':
        'Lineal o logarítmica (Log); Auto: como la dibuja el diagrama. Los '
        'campos y líneas del diagrama siguen su trazo verdadero en la otra '
        'escala; en un eje logarítmico las muestras en 0 o por debajo '
        'quedan fuera del marco y se cuentan así. Un eje con una segunda '
        'escala (la ε del diagrama Sr-Nd) conserva la suya.',
}
