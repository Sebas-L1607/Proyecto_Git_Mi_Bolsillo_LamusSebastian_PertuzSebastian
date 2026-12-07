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
| 15 | git merge RAMA | Integrar las ramas | 13, 14, 15 |
| 16 | git revert HASH | Revertir un commit donde hubo un error | 16, 17 |
| 17 | git log --oneline | Revisar los commits hechos | 16, 17, 18, 27 |
| 18 | git branch -D RAMA | Borrar la rama | 29 |

## Evidencias de configuracion y flujos de git




