# -*- mode: python ; coding: utf-8 -*-


a = Analysis(
    ['bloco_de_not.py'],
    pathex=[],
    binaries=[],
    datas=[('D:\\xampp\\htdocs\\bases\\Bloco de notas\\assets', 'assets')],
    hiddenimports=[],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name='Bloco de Notas',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=['D:\\xampp\\htdocs\\bases\\Bloco de notas\\assets\\Bloc_App.ico'],
)
