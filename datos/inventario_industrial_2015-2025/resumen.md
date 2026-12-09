# Inventario de tesis de Ingeniería Industrial – UNI (2015–2025)

**151 trabajos** de la colección *Ingeniería Industrial* del Repositorio Institucional UNI, extraídos el 10/11/2026 con la API pública del repositorio.

- `tesis/`: un JSON por tesis. `inventario.json` las tiene todas juntas e `inventario.csv` sirve para abrirlas en Excel.
- **Datos tomados del repositorio:** título, autores, año, asesor (y ORCID), jurados, tipo de trabajo, grado, área OCDE, palabras clave, resumen, acceso, licencia y enlaces.
- **Datos inferidos por Claude** (el repositorio no los tiene): `linea_investigacion` (una de las 9 líneas oficiales de la FIIS, R.D. 0215-18, con confianza y justificación), `tema_principal` y `sector_empresa`. Revísalos antes de citarlos.
- Jurados, ORCID y área OCDE solo aparecen en los registros cargados con el formato RENATI (sobre todo desde 2019); en los demás quedan en `null`.
- No se incluyen los DNIs de autores ni asesores.

## Por año

| | N.º |
|---|---:|
| 2015 | 24 |
| 2016 | 18 |
| 2017 | 23 |
| 2018 | 18 |
| 2019 | 23 |
| 2020 | 4 |
| 2021 | 9 |
| 2022 | 10 |
| 2023 | 5 |
| 2024 | 8 |
| 2025 | 9 |

## Por tipo de trabajo

| | N.º |
|---|---:|
| Tesis | 109 |
| Trabajo de suficiencia profesional | 31 |
| Informe de suficiencia | 9 |
| Informe de competencia profesional | 2 |

## Por línea de investigación (inferida)

| | N.º |
|---|---:|
| Modelos de mejoramiento de la producción | 93 |
| Emprendimiento e innovación, producción, competitividad y desarrollo empresarial | 26 |
| Sistemas de información | 12 |
| Ciencia tecnológica y medio ambiente | 11 |
| Gestión del conocimiento, medios organizacionales en contextos inclusivos y globales | 4 |
| Desarrollo de mercados, productos y marcas | 4 |
| Creación de negocios innovadores | 1 |

## Confianza de la línea inferida

| | N.º |
|---|---:|
| alta | 99 |
| media | 49 |
| baja | 3 |

## Temas más frecuentes (inferido)

| | N.º |
|---|---:|
| Lean Manufacturing | 12 |
| Mejora de procesos | 10 |
| Gestión de inventarios | 10 |
| Seguridad y salud ocupacional | 8 |
| Lean Six Sigma | 7 |
| Gestión de compras | 6 |
| Gestión de proyectos | 5 |
| Six Sigma | 5 |
| Gestión logística | 5 |
| Sistema de gestión de calidad | 5 |
| Optimización / Investigación de operaciones | 4 |
| Gestión de mantenimiento | 4 |
| Gestión de almacenes | 4 |
| Gestión por procesos | 4 |
| Planeamiento estratégico | 4 |
| SMED | 3 |
| Metodología 5S | 2 |
| Gestión financiera | 2 |
| Gestión de la cadena de suministro | 2 |
| Gestión de costos | 2 |

## Sector de la empresa (inferido)

| | N.º |
|---|---:|
| Manufactura | 25 |
| Retail / Comercio | 19 |
| Metalmecánica | 11 |
| Servicios | 11 |
| Logística y transporte | 8 |
| Textil y confecciones | 8 |
| Alimentos y bebidas | 8 |
| Construcción | 7 |
| Banca y finanzas | 6 |
| Minería | 6 |
| Agroindustria | 5 |
| Sector público | 5 |
| Salud | 5 |
| Educación | 4 |
| Química | 4 |
| Telecomunicaciones | 4 |
| Energía | 3 |
| No especificado | 3 |
| Siderurgia | 2 |
| Farmacéutica | 2 |

## Asesores con más tesis

| | N.º |
|---|---:|
| Zárate Otárola, Leónidas Benito | 19 |
| Lau Carrillo, Carmen Ivonne | 13 |
| Egúzquiza Figueroa, María Enerina | 11 |
| Sotelo Villena, Juan Carlos | 11 |
| Valdivia Camacho, Gloria Esther | 10 |
| Huamaní Huamaní, Gloría Teresita | 7 |
| Flores Bashi, Carlos Antonio | 7 |
| Leyton Díaz, Víctor Adolfo | 5 |
| Valencia Napán, Adolfo Eleazar | 5 |
| Caicedo Bustamante, Víctor Antonio | 5 |
| Krajnik Stulin, Franco Luciano | 4 |
| Falconi Vásquez, Rodolfo Elías | 4 |
| Flores Cisneros, Ernesto Robinson | 4 |
| Hiromoto Hiromoto, Felipe Tsutomu | 3 |
| Monzón Fernández, Jorge Felipe | 3 |
| Llancce Mondragón, Luisa | 3 |
| Arce Solís, Teófila Irene | 3 |
| Villanueva Herrera, José Alberto | 3 |
| Zuloaga Rotta, Luis Alberto | 2 |
| Agüero Mauricio, Alfredo Rolando | 2 |
| Sedano Santiago, Inocente Cirilo | 2 |
| Ponce Sánchez, Carlos Fidel | 2 |
| Acuña Pinaud, Leoncio Luis | 2 |
| Miranda Torres, César Aurelio | 2 |
| Eyzaguirre Tejada, Roberto Erasmo | 2 |

## Acceso al PDF

| | N.º |
|---|---:|
| restringido | 129 |
| abierto | 22 |

## Observaciones de calidad de datos

- En el repositorio, la tesis [20.500.14076/27727](https://repositorio.uni.edu.pe/handle/20.500.14076/27727) (Scrum en un proyecto de software) tiene el mismo resumen que la [20.500.14076/27729](https://repositorio.uni.edu.pe/handle/20.500.14076/27729) (programación lineal). Es un error de carga de la UNI; la primera se clasificó por su título y palabras clave.
- Tres tesis tienen la línea inferida con confianza **baja**: 4013 (asignación de docentes), 5600 (manual de contrataciones públicas) y 6080 (tablero de indicadores de seguridad). Conviene revisarlas a mano.
- No hay tesis de 2026 en este inventario. Las maestrías y doctorados de la FIIS no están incluidos (solo pregrado).
