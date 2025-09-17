Este script foi desenvolvido por Julio Cesar Rossoni (favor manter os créditos).
O uso deste script é livre para fins didáticos. Não me responsabilizo pelo uso do mesmo!

Este script foi desenvolvido em Python 3.13.7 em ambiente Windows. Não realizei nenhum tipo de teste em ambiente Linux (use por sua conta e risco!)

Para o correto funcionamento, você deverá criar uma estrutura com duas pastas:

 - backup
 - logs

Este script conecta via telnet aos switchs listados no arquivo switches.txt sendo informado o ip e a senha separada por virgula.
Ele salvará a configuração atual do switch na pasta backup usando como predefinição o hostname do switch+timestamp (data e hora) em formato .txt

Ele informará nos logs se foi ou não bem sucedido no backup bem como tentará 3 vezes a conexão em caso de falha.

Em conjunto a isto ele retornará na tela os switchs que obtiveram sucesso do backup e os que apresentaram quaisquer tipo de falhas além de uma barra de progressão referente a quantidade de switchs cadastrados.

Espero que goste e faça bom uso.

Atenciosamente.
Julio Cesar Rossoni.