# Logica_de_programa-ao
Conteúdo - Curso de Lógica de Programação 
IJCPM RIOMAR KENNEDY

# COMANDOS INICIAIS DO GIT

## CLONAR
git clone
<!-- para colar o caminho do repositório
 utilize [SHIFT] + [INSERT] -->

## PRIMEIRA CONEXÃO DO USUÁRIO DO REPOSITÓRIO
git config --global user.email "felipepabloprof@gmail.com"
git config --global user.name "felipepabloprof-hub"
 
 <!-- É importante estar conectado no github para 
 o sistema permitir atualização. -->

 ## ROTINA PARA ATUALIZAR O REPOSITÓRIO
 git add .
 git commit -m "nome da atualização"
 git push

## ROTINA PARA ATUALIZAR LOCAL (DOWNLOAD)
git pull origin main

o main é o branch principal do repositório

## USO DO BRANCH
git branch
<!-- listar as branch(ramos da árvore principal) -->

git switch -c nomenovabranch
<!-- criar nova branch -->

git switch nomedabranch
<!-- para mudar de branch -->

git push -u origin nomedabranch
<!-- sempre na primeira vez, depois
 só use o git push -->