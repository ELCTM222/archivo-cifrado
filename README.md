# Archivo cifrado

Este repositorio contiene exclusivamente un archivo cifrado. No contiene texto de la copia original ni la clave. El cifrado usa AES-256-GCM con clave aleatoria de 32 bytes y nonce de 12 bytes. La clave se entrega por separado y debe mantenerse privada.

## Recuperar el archivo

1. Descarga memoria.enc y descifrar.py en la misma carpeta.
2. Instala la biblioteca cryptography si hace falta: `python -m pip install cryptography`.
3. Ejecuta `python descifrar.py memoria.enc memoria.zip` e introduce la clave cuando se te pida. Descomprime el ZIP recuperado localmente.

Una clave incorrecta o un archivo manipulado no producirán el ZIP. No publiques ni guardes la clave junto con el archivo cifrado. Quien obtenga la clave y la copia cifrada podrá abrirla; no hay revocación de copias que ya se hayan descargado.
