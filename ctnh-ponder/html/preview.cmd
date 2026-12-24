@echo off
setlocal
pushd "%~dp0"
if not exist ".deps\tree_sitter_java\__init__.py" (
    python -m pip install --target .deps tree-sitter==0.27.0 tree-sitter-java==0.23.5
    if errorlevel 1 goto fail
)
if not exist ".deps\node_modules\three\build\three.min.js" goto install
if exist ".deps\node_modules\lucide\dist\umd\lucide.min.js" goto build
:install
call npm install --prefix .deps --no-audit --no-fund three@0.160.1 lucide@0.468.0
if errorlevel 1 goto fail
:build
python -B -X utf8 preview.py
if errorlevel 1 goto fail
start "" "%CD%\exports\ctnh.html"
popd
exit /b 0
:fail
pause
popd
exit /b 1
