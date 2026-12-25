"""Descifra un archivo MEMENC1 con AES-256-GCM. Requiere cryptography."""
from pathlib import Path
from getpass import getpass
import sys
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.exceptions import InvalidTag

src = Path(sys.argv[1] if len(sys.argv) > 1 else 'memoria.enc')
out = Path(sys.argv[2] if len(sys.argv) > 2 else 'memoria.zip')
try:
    key = bytes.fromhex(getpass('Clave privada (64 caracteres hex): ').strip())
    if len(key) != 32:
        raise ValueError('La clave debe tener 32 bytes')
    data = src.read_bytes()
    if len(data) < 35 or data[:7] != b'MEMENC1':
        raise ValueError('Formato inválido')
    plain = AESGCM(key).decrypt(data[7:19], data[19:], data[:7])
    with out.open('xb') as f:
        f.write(plain)
    print(f'Archivo descifrado: {out}')
except (InvalidTag, ValueError) as error:
    sys.exit('Clave incorrecta o archivo alterado; no se escribió ninguna información.')
