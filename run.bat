@echo off

python 3tiles.py
python 6tiles.py
python 9tiles.py
python 12tiles.py

python 5tiles.py
python 8tiles.py
python 11tiles.py
python 14tiles.py

python 4tiles.py
python 7tiles.py
python 10tiles.py
python 13tiles.py

REM this is for generating the waits for above, matched line to line.
python 4tiles_machi.py
python 7tiles_machi.py
python 10tiles_machi.py
python 13tiles_machi.py

python 5tiles_tenpai.py
python 8tiles_tenpai.py
python 11tiles_tenpai.py
python 14tiles_tenpai.py

pause