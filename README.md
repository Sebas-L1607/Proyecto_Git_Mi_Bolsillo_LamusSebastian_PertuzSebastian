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

### Configuración de Git
Archivo: 06-git-config-list.png.
![Placeholder](https://drive.google.com/file/d/18kafqZLxEX6uT6G8JT6xKzh6hUWReOXv/view?usp=drive_link)

### Inicialización del repositorio y creación de main
Archivo: 01-git-init-branch-main.png.
![Placeholder](https://drive.google.com/file/d/1I6Tbdb_hBCENPXLKPXC_xqHmM4X_mSTA/view?usp=drive_link)

### Configuración del remoto origin
Archivo: 03-git-remote-add-origin-verificacion.png.
![Placeholder](https://drive.google.com/file/d/1i7jh-PJLJ0alw_1UhYsv9UMj9m49flFA/view?usp=drive_link)

### Primer push de main
Archivo: 05-git-push-inicial-main.png.
![Placeholder](https://drive.google.com/file/d/1tlKxiF5R0jmIilJ8znV_UrnJg2pfK3Vd/view?usp=drive_link)

#### Configuración y clonación 
Archivo: 19-git-config-y-clone-integrante-b.jpeg.
![Placeholder](https://drive.google.com/file/d/1Wxh7Ja21ATVFHg79uvakxusDzSqDAxeU/view?usp=drive_link)

### Historial inicial del repositorio clonado
Archivo: 20-git-graph-main-tras-clonacion.jpeg.
![Placeholder](https://drive.google.com/file/d/1g0ctbXAwpOge8kvC_hIhIaWndYXq06dX/view?usp=drive_link)

#### Cambio a main y verificación de sincronización
Archivo: 07-git-checkout-main-pull-al-dia.png.
![Placeholder](https://drive.google.com/file/d/1v-VVewRhQ_Pgnt3y1bgT9PJdueiVPmjd/view?usp=drive_link)

#### Creación y cambio a feature/registrar-gasto
Archivo: 08-git-branch-switch-registrar-gasto.png.
![Placeholder](https://drive.google.com/file/d/1DepZqNNYgndon1x5n8k0D8DnpFypMt-F/view?usp=drive_link)

### Creación de feature/listar-total y pull 
Archivo: 21-git-pull-y-checkout-feature-listar-total.jpeg.
![Placeholder](https://drive.google.com/file/d/1UYngRBMNSccQVN5HSLJYxF2Rx-ZIVriH/view?usp=drive_link)

### Intento de commit con cambios pendientes de preparar
Archivo: 02-git-commit-intento-sin-staging.png.
![Placeholder](https://drive.google.com/file/d/1U6oGMrVZh4OWHDhzcgHclV8EmpaTdv5t/view?usp=drive_link)

### Publicación de feature/registrar-gasto
Archivo: 11-git-push-feature-registrar-gasto.png.
![Placeholder](https://drive.google.com/file/d/1sMyrg0yMYnjqEIBNxdq0fRZ_bDI3JIpI/view?usp=drive_link)

### Actualización de main mediante pull
Archivo: 12-git-pull-main-fast-forward.png.
![Placeholder](https://drive.google.com/file/d/16takXxAytALTByYZHy7aNOWG73rBeR8V/view?usp=drive_link)

### Formulario del pull request del listado
Archivo: 23-github-formulario-pull-request-listar-total.jpeg.
![Placeholder](https://drive.google.com/file/d/14LB_5FGDTKZoI8O7O_-QuO7zJKwrDxHv/view?usp=drive_link)

### Commits y cambios de feature/listar-total
Archivo: 24-github-commits-y-diff-feature-listar-total.jpeg.
![Placeholder](https://drive.google.com/file/d/1VVMMId3enOzE27ptnig2H369ypBC8v_E/view?usp=drive_link)

### Pull request del listado abierto
Archivo: 25-github-pull-request-listar-total-abierto.jpeg.
![Placeholder](https://drive.google.com/file/d/1aEympde_gsRBZamqUKA6y-vt4ifttDcv/view?usp=drive_link)

### Creación de la rama de documentación y revisión del README
Archivo: 29-git-branch-switch-y-status-documentation.png.
![Placeholder](https://drive.google.com/file/d/1uLys282-LjUqPutdWIAOZ4M2lrCmihL9/view?usp=drive_link)


