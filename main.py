import sqlite3

from fastapi import FastAPI, HTTPException
from contextlib import contextmanager
from pydantic import BaseModel

DB = 'database.db'
app = FastAPI()

class articolo(BaseModel):
    titolo: str
    testo: str

conn = sqlite3.connect(DB, check_same_thread=False)
cur = conn.cursor()

cur.execute(
    'create table if not exists articoli(id_articolo integer primary key autoincrement, titolo text not null, testo text)'
)
conn.commit()

@app.get('/articoli/read')
def read_all():
    try:
        cur.execute('select * from articoli')
        righe = cur.fetchall()
        return [{'Id articolo': riga[0], 'Titolo':riga[1], 'Testo':riga[2]} for riga in righe]
    except Exception as e:
        return HTTPException(status_code=400, detail='bhooo proviamo')
    
@app.get('/articoli/readone/{id}')
def read(id:int):
    try:
        cur.execute('select * from articoli where id_articolo = ?', (id,)) # (id, ) bisogna scrivere in questo modo perché .execute richiede più valori
        riga = cur.fetchone()
        if riga is None:
            return {'Non esiste! Riprova!'}
        else:
            return {'Id articolo': riga[0], 'Titolo':riga[1], 'Testo':riga[2]}
    except Exception as e:
        return HTTPException(status_code=400, detail='qualcosa non funziona chiedi a chatgpt')

@app.post('/articoli/create')
def create(a:articolo):
    try:
        cur.execute('insert into articoli(titolo,testo) values(?,?)', (a.titolo,a.testo))
        conn.commit()
    except Exception as e:
        return HTTPException(status_code=400, detail='qualcosa è andato storto')

@app.delete('/articoli/delete/{id}')
def delete(id:int):
    try:
        cur.execute('select * from articoli where id_articolo = ?', (id,)) 
        riga = cur.fetchone()
        cur.execute('delete from articoli where id_articolo = ?', (id,))
        return {'Messaggio': f'Complimenti hai eliminato l\'articolo numero {riga[0]} con il Titolo: {riga[1]}' }
    except:
        return HTTPException(status_code=400, detail='Bro qualcosa è andato storto')

@app.put('/articoli/update/{id}')
def update(a:articolo,id:int):
    try:
        cur.execute('select * from articoli where id_articolo = ?', (id,))
        riga = cur.fetchone()
        cur.execute('update articoli set titolo = ?,testo = ? where id_articolo = ?', (a.titolo,a.testo,id))
        conn.commit()
        cur.execute('select * from articoli where id_articolo = ?', (id,))
        riga_nuova = cur.fetchone()
        return {'Messaggio': f'Hai aggiornato l\'articolo numero {riga[0]} sostituendo il titolo vecchio: {riga[1]}, con il nuovo: {riga_nuova[1]}, oppure hai modificato il testo'}
    except:
        return HTTPException(status_code=400, detail='Non ho voglia di dirti cosa hai sbagliato')


@app.put('/articoli/update-titolo/{id}')
def update_titolo(a:articolo,id:int):
    try:
        cur.execute('select * from articoli where id_articolo = ?', (id,))
        riga = cur.fetchone()
        cur.execute('update articoli set titolo = ? where id_articolo = ?', (a.titolo,id))
        conn.commit()
        cur.execute('select * from articoli where id_articolo = ?', (id,))
        riga_nuova = cur.fetchone()
        return {'Messaggio': f'Hai aggiornato l\'articolo numero {riga[0]} sostituendo il titolo vecchio: {riga[1]}, con il nuovo: {riga_nuova[1]}'}
    except:
        return HTTPException(status_code=400, detail='Non ho voglia di dirti cosa hai sbagliato')

@app.put('/articoli/update-testo/{id}')
def update_testo(a:articolo,id:int):
    try:
        cur.execute('update articoli set testo = ? where id_articolo = ?', (a.testo,id))
        conn.commit()
        return {'Messaggio': f'Hai aggiornato il testo'}
    except:
        return HTTPException(status_code=400, detail='Non ho voglia di dirti cosa hai sbagliato')