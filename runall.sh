# rm linki.txt zwiazki.txt cmls.xml molecules.txt
# python links.py
# python scrapSmiles.py

rm cmls.xml molecules.txt
python parseSmiles.py > logs.txt 2>&1
