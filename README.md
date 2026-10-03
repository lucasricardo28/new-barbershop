# new-barbershop
Iniciando o projeto ? Use os comandos:

Iniciando virtualização para iniciar o projeto
*Iniciando env
# python3 -m venv env
* Activando o env criado 
# source env/bin/activate 

Instalando a dependência flask para poder rodar o flamework
# pip install flask

Por fim não esquece de subir o servidor:
# pythob3 app.py runserver

*lembrando: app.py é o arquivo principal 


Caso você use o docker e não queira usar docker compose:
Use o comando para levantar o banco de dados 
docker run -d -p 3306:3306 -e MYSQL_ROOT_PASSWORD=root -e MYSQL_DATABASE=new_barbershop -e MYSQL_USERNAME=ricardo.martins -e MYSQL_PASSWORD=ricardo123 mysql:8.0