@echo off
echo --- Ativando ambiente virtual ---
call venv\Scripts\activate

echo --- Compilando motor Mojo ---
mojo build backend/engine.mojo -o backend/engine.exe

echo --- Iniciando o Stalker na porta 8000 ---
cd backend
python -m uvicorn main:app --reload