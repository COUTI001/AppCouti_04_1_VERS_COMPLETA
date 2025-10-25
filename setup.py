from cx_Freeze import setup, Executable

options = {
    'build_exe': {
        'include_files': [
            'Log_Couti_01.png',
            'Log_CPesFN_01.png',
            'Mod_Log_02.ico'
        ]
    }
}

setup(
    name="AppCouti_04_1",
    version="1.0",
    description="Cadastro de Documentos",
    options=options,
    executables=[Executable("telaLogin.py", icon="Mod_Log_02.ico")]
)
