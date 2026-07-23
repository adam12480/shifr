import pyAesCrypt

BUFFER_SIZE = 512 * 1024

def decrypt_file(input_file, output_file, password):

    pyAesCrypt.decryptFile(
        input_file,
        output_file,
        password,
        BUFFER_SIZE
    )