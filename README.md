# MI BOLSILLO

MiBolsillo registra, lista y suma gastos desde la consola. Guarda los datos en un archivo local para recuperarlos cuando se vuelve a ejecutar.

## Intgrantes y aportes

| Integrante | Usuario Github | Aporte |
|:--------|:------:|------:|
| Sebastian Lamus | Sebas-L1607 | Creación de la estructura base y el remoto.Implementación del registro y la persintencia. Agregar la validacion y el documento de configuracion |
| Sebastian Pertuz | sebastianpertuz72-cpu | Clonación del repositorio. Implementación del listado y el total. Resolucion del conflicto y documento las pruebas |

## Ejecución 

Desde la carpeta del proyecto y con Python instalado


| Modulo | Acción | 
|:--------|:------:|
| main.py | Ejecutar el menu de opciones del código MiBolsillo | 
| registrar.py | Registrar gastos en MiBolsillo | 
| listar.py | Listar gastos en MiBolsillo |
| total.py | Ver total gastado en MiBolsillo |

main.py carga los datos y ejecuta el menú. Para los decimales se escribe un punto al ingresar el monto. La descripción y la categoría se escriben sin punto y coma porque ese carácter separa los campos de gastos.txt. El archivo se crea en la carpeta desde donde se ejecuta el programa y está excluido de Git.

## Flujo de Git


| # | Comando | Uso en el proyecto | Capturas |
|:--------|:--------:|:------:|------:|
| 1 | git config --global user.name | Configurar del perfil de Github de cada autor | 06, 19 |
| 2 | git config --global user.email | Configurar del email de cada autor | 06 |
| 3 | git init | Crear del repositorio local | 01, 19 | 
| 4 | git git branch -M main | Nombrar la rama principal "main" | 01 |
| 5 | git remote add origin URL | Vincular el repositorio local con el remoto | 03 |
| 6 | git push -u origin main | Publicar la primera version en el repositorio remoto | 05 | 
| 7 | git clone URL | Obtener copia del repositorio en el repositorio local del perfil B | 19 |
| 8 | git branch RAMA | Crear una rama | 08, 29 |
| 9 | git checkout RAMA / git switch RAMA | Cambiar entre ramas | 07, 08, 12, 21, 29 |
| 10 | git status | Revisar cambios  | 09, 19, 29 |
| 11 | gits add . | Preparar cambios en el Stage Area| 09, 11, 15 |
| 12 | git commit -m "mensaje" | Guardar cambios con mensaje Conventional Commits | 09, 10, 11, 27 |
| 13 | git push | Publicar cambios en el repositorio remoto | 05, 11, 15, 16 |
| 14 | git pull | Recibir cambios del repositorio demoto | 07, 08, 12, 21 |
| 15 | git merge RAMA | Integrar las ramas | 13, 14, 15, 30|
| 16 | git revert HASH | Revertir un commit donde hubo un error | 16, 17 |
| 17 | git log --oneline | Revisar los commits hechos | 16, 17, 18, 27 |
| 18 | git branch -D RAMA | Borrar la rama | 29, 30 |

## Evidencias de configuracion y flujos de git

#### Configuración de Git
Archivo: 06-git-config-list.png.
![Placeholder](https://drive.google.com/thumbnail?id=18kafqZLxEX6uT6G8JT6xKzh6hUWReOXv&sz=s1600)

#### Inicialización del repositorio y creación de main
Archivo: 01-git-init-branch-main.png.
![Placeholder](https://drive.google.com/thumbnail?id=1I6Tbdb_hBCENPXLKPXC_xqHmM4X_mSTA&sz=s1600)

#### Configuración del remoto origin
Archivo: 03-git-remote-add-origin-verificacion.png.
![Placeholder](https://drive.google.com/thumbnail?id=1i7jh-PJLJ0alw_1UhYsv9UMj9m49flFA&sz=s1600)


#### Primer push de main
Archivo: 05-git-push-inicial-main.png.
![Placeholder](https://drive.google.com/thumbnail?id=1tlKxiF5R0jmIilJ8znV_UrnJg2pfK3Vd&sz=s1600)

##### Configuración y clonación 
Archivo: 19-git-config-y-clone-integrante-b.jpeg.
![Placeholder](https://drive.google.com/thumbnail?id=1Wxh7Ja21ATVFHg79uvakxusDzSqDAxeU&sz=s1600)

#### Historial inicial del repositorio clonado
Archivo: 20-git-graph-main-tras-clonacion.jpeg.
![Placeholder](https://drive.google.com/thumbnail?id=1g0ctbXAwpOge8kvC_hIhIaWndYXq06dX&sz=s1600)

##### Cambio a main y verificación de sincronización
Archivo: 07-git-checkout-main-pull-al-dia.png.
![Placeholder](https://drive.google.com/thumbnail?id=1v-VVewRhQ_Pgnt3y1bgT9PJdueiVPmjd&sz=s1600)

##### Creación y cambio a feature/registrar-gasto
Archivo: 08-git-branch-switch-registrar-gasto.png.
![Placeholder](https://drive.google.com/thumbnail?id=1DepZqNNYgndon1x5n8k0D8DnpFypMt-F&sz=s1600)

#### Creación de feature/listar-total y pull 
Archivo: 21-git-pull-y-checkout-feature-listar-total.jpeg.
![Placeholder](https://drive.google.com/thumbnail?id=1UYngRBMNSccQVN5HSLJYxF2Rx-ZIVriH&sz=s1600)

#### Intento de commit con cambios pendientes de preparar
Archivo: 02-git-commit-intento-sin-staging.png.
![Placeholder](https://drive.google.com/thumbnail?id=1U6oGMrVZh4OWHDhzcgHclV8EmpaTdv5t&sz=s1600)

#### Publicación de feature/registrar-gasto
Archivo: 11-git-push-feature-registrar-gasto.png.
![Placeholder](https://drive.google.com/thumbnail?id=1sMyrg0yMYnjqEIBNxdq0fRZ_bDI3JIpI&sz=s1600)

#### Actualización de main mediante pull
Archivo: 12-git-pull-main-fast-forward.png.
![Placeholder](https://drive.google.com/thumbnail?id=16takXxAytALTByYZHy7aNOWG73rBeR8V&sz=s1600)

#### Formulario del pull request del listado
Archivo: 23-github-formulario-pull-request-listar-total.jpeg.
![Placeholder](https://drive.google.com/thumbnail?id=14LB_5FGDTKZoI8O7O_-QuO7zJKwrDxHv&sz=s1600)

#### Commits y cambios de feature/listar-total
Archivo: 24-github-commits-y-diff-feature-listar-total.jpeg.
![Placeholder](https://drive.google.com/thumbnail?id=1VVMMId3enOzE27ptnig2H369ypBC8v_E&sz=s1600)

#### Pull request del listado abierto
Archivo: 25-github-pull-request-listar-total-abierto.jpeg.
![Placeholder](https://drive.google.com/thumbnail?id=1aEympde_gsRBZamqUKA6y-vt4ifttDcv&sz=s1600)

#### Creación de la rama de documentación y revisión del README
Archivo: 29-git-branch-switch-y-status-documentation.png
![Placeholder](https://drive.google.com/thumbnail?id=1uLys282-LjUqPutdWIAOZ4M2lrCmihL9&sz=s1600)

#### Integración y eliminación local de la rama documentation
Archivo: 30-git-merge-y-eliminacion-rama-documentation.png
![Placeholder](https://drive.google.com/thumbnail?id=1TK_Kf9PY3h99YOQzsLO-pc_x65GrQS17&sz=s1600)

## Conflicto de fusión

El listado ya estaba integrado en main cuando intentamos fusionar feature/registrar-gasto. Git marcó un conflicto en el README. Current Change mostraba la descripción de main sobre la consulta de gastos y el total. Incoming Change mostraba el texto de la rama de registro. Both Changes habría conservado ambos bloques.

Opción que usamos y por qué: Resolvimos el conflicto editando manualmente el bloque del README. Dejamos una sola frase que describe las tres funciones de Mi Bolsillo: registrar, listar y sumar gastos. Conservar solo Current habría dejado por fuera el registro. Aceptar Incoming tal como aparecía habría conservado dos líneas de introducción, y Both habría reunido ambos bloques con información repetida.

#### Conflicto al fusionar feature/registrar-gasto
Archivo: 13-git-merge-conflicto-en-terminal.png.
![Placeholder](https://drive.google.com/thumbnail?id=1wH_KvLX4NywVmdSoZCkkRwXwXprZMpuu&sz=s1600)

#### Versiones Current e Incoming en VS Code
Archivo: 14-git-merge-conflicto-readme-en-editor.png.
![Placeholder](https://drive.google.com/thumbnail?id=1lUkr1FoBqWMHYVkjGYU4ekr7MOR5L0Pm&sz=s1600)

#### Publicación de main después de resolver el conflicto
Archivo: 15-git-push-main-tras-resolver-conflicto.png.
![Placeholder](https://drive.google.com/thumbnail?id=1EJwICRJ5JPVxTwHkkdFn3mQnfnbW4n1k&sz=s1600)

## Error simulado y reversión

En fix/validar_valor1 publicamos el error simulado en total.py con el commit f93255d. Ejecutamos git revert f93255d y el historial local mostró el nuevo commit 1a55ab1, seguido del commit original.

#### Publicación del error simulado en fix/validar_valor1
Archivo: 16-git-push-error-simulado-e-inicio-revert.png.
![Placeholder](https://drive.google.com/thumbnail?id=1P007XuMfWO29qAu8oVjF8_H1MYJfLDgM&sz=s1600)

#### Reversión de f93255d en el editor
Archivo: 17-git-revert-f93255d-editor.png.
![Placeholder](https://drive.google.com/thumbnail?id=19b9LQZNNISjaokaG_JJTT7hKxatmeHk6&sz=s1600)

#### Confirmación local del commit de reversión
Archivo: 18-git-log-revert-confirmado-local.png.
![Placeholder](https://drive.google.com/thumbnail?id=1Jdkr2fetD55IF5rvwKShSaGzXQnpdpBf&sz=s1600)

#### Publicación del commit de reversión
Archivo: 18-git-log-revert-confirmado-local.png.
![Placeholder](https://drive.google.com/thumbnail?id=1Jdkr2fetD55IF5rvwKShSaGzXQnpdpBf&sz=s1600)

## Ejercicio adicional en fix/total

Estas capturas corresponden al commit ae0d7fe y al editor de su reversión en fix/total.

#### Commit e historial del error simulado en fix/total
Archivo: 27-git-commit-y-log-error-simulado-fix-total.jpeg.
![Placeholder](https://drive.google.com/thumbnail?id=1kH3jSp94GhZCmObu6OJsKdeyhQqRG0Sw&sz=s1600)

#### Editor de la reversión en fix/total
Archivo: 28-git-revert-fix-total-editor.jpeg.
![Placeholder](https://drive.google.com/thumbnail?id=1K5hK7D_9C8R-EdZwxpRzKPyqA59j_b0p&sz=s1600)

## Pruebas finales

| # | Prueba | Resultado observado | Evidencia |
|---:|---|---|---|
| 1 | Intentar registrar un gasto con `hola`, `-1` y `0`. | El programa rechaza los tres valores y vuelve a pedir el monto. | 31 |
| 2 | Registrar **Brunch** en la categoría **Comida** por $45.000. | El programa confirma el registro. | 31 |
| 3 | Seleccionar la opción **2. Listar gastos**. | Aparecen Cena ($10.000), Bus ($5.000), Medicina ($45.000) y Brunch ($45.000). | 31 |
| 4 | Seleccionar la opción **3. Ver total gastado**. | El programa muestra **4 gastos** y un total de **$105.000**. | 31 |
| 5 | Salir con la opción **4**, volver a ejecutar `python3 main.py` y listar los gastos. | Los mismos cuatro gastos aparecen al volver a abrir el programa. | 31 |
| 6 | Ejecutar el listado con la lista vacía. | Aparece el mensaje «No hay gastos registrados». | 22 |

#### Validación, registro, listado, total y persistencia
Archivo: 31-pruebas-finales-validacion-listado-total-y-persistencia.png.
![Placeholder](https://drive.google.com/thumbnail?id=1E2nGn-K4_p0t7V3wY9Umi47SGa5mNeXc&sz=s1600)

#### Listado sin gastos
Archivo: 22-python-prueba-listado-sin-gastos.jpeg.
![Placeholder](https://drive.google.com/thumbnail?id=1HBEDPOAm_Z4hvVjRjaDasT8D8qANaOJa&sz=s1600)