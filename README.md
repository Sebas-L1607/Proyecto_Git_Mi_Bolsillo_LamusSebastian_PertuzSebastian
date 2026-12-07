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

| Comando | Uso en el proyecto | 
|:--------|:------:|
| git config --global user.name | Configurar del perfil de Github de cada autor |
| git config --global user.email | Configurar del email de cada autor |
| git init | Crear del repositorio local |
| git git branch -M main | Nombrar la rama principal "main" |
| git remote add origin URL | Vincular el repositorio local con el remoto |
| git push -u origin main | Publicar la primera version en el repositorio remoto |
| git clone URL | Obtener copia del repositorio en el repositorio local del perfil B |
| git branch RAMA | Crear una rama |
| git checkout RAMA / git switch RAMA | Cambiar entre ramas |
| git status |  |
| gits add . |  |
| git commit -m "mensaje" |  |
| git push |  |
| git pull |  |
| git merge RAMA |  |
| git revert HASH |  |
| git log --oneline |  |
| git branch -D RAMA |  |
| git push origin |  |
