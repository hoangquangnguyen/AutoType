#create venv
python -m venv venv

#active venv

#install requirement lib
pip install -r requirements.txt

#build execute file
pyinstaller --onefile app.py
