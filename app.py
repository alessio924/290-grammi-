from flask import Flask, render_template
from urllib.parse import quote
from urllib.parse import quote_plus
import os
import urllib.request
import time
import json





app= Flask(__name__)

@app.route("/")
def home():
    pizze=[
        {"nome": "Margherita",
         "prezzo": "7,50€",
         "ingredienti": "Pomodoro, mozzarella, basilico"
         },

        {"nome": "Diavola",
        "prezzo": "8,50€",
        "ingredienti": "Pomodoro, mozzarella, Salame piccante"
        },

        {"nome": "Marinara",
        "prezzo": "6.50€",
        "ingredienti": "pomodoro, aglio, origano"},
    ]



    storia= [
        "Ogni grande storia nasce da una passione.",
        "La nostra nasce dall’amore autentico per la pizza." ,
        "290 Grammi non è solo un numero,ma una scelta precisa: ",
        "il peso perfetto del nostro impasto,",
        " pensato per offrire una pizza leggera,",
        "equilibrata e incredibilmente digeribile.",
        "Dietro questo progetto ci sono Luigi e Michele, ",
        "due amici uniti dalla stessa passione e ",
        "dallo stesso sogno: creare un luogo dove",
        "la tradizione della pizza incontra qualità, ",
        "cura e semplicità. Giorno dopo giorno",
        "selezioniamo materie prime di qualità,",
        "lavoriamo l’impasto con pazienza e rispetto ",
        "dei tempi, perché crediamo che le cose ",
        "buone abbiano bisogno di attenzione e ",
        "amore. Il forno acceso, il profumo ",
        "dell’impasto e la voglia di farvi stare bene",
        "sono il cuore di <strong>290 Grammi</strong>.",
        "Benvenuti nella nostra casa,",
        "dove ogni pizza racconta la nostra storia.",
    ]

    messaggio_wa= quote("ciao 290 grammi; vorrei prenotare un tavolo!")
    whatsapp_url = f"https://wa.me/393888718146?text={messaggio_wa}"

    indirizzo_maps = "290 grammi, Via Enrico Fioretti, 5, 83100 Avellino AV"
    maps_url = f"https://www.google.com/maps/search/?api=1&query={quote_plus(indirizzo_maps)}"



    
    return render_template(
        "index.html",
        nome_pizzeria="290 grammi",
        pizze=pizze,
        storia=storia,
        whatsapp_url=whatsapp_url,
        maps_url=maps_url
        
    )

@app.route("/menu")

def pagine_menu():

    menu=[
        {"nome": "Margherita",
         "prezzo": "7,50€",
         "ingredienti": "Pomodoro, mozzarella, basilico"
         },

        {"nome": "Diavola",
        "prezzo": "8,50€",
        "ingredienti": "Pomodoro, mozzarella, Salame piccante"
        },

        {"nome": "Marinara",
        "prezzo": "6.50€",
        "ingredienti": "pomodoro, aglio, origano"},

        {"nome": "Bufalina",
        }

    ]




    
    return render_template(
        "menu.html",
        nome_pizzeria="290 grammi",
        menu=menu,
    )

@app.route("/starter")

def pagine_starter():
    
    starter=[
        {"nome": "Bruschetta",
         "prezzo": "5,00€",
         "ingredienti": "Pane tostato, pomodoro, aglio, olio d'oliva"
         },

        {"nome": "Olive all'ascolana",
        "prezzo": "6,50€",
        "ingredienti": "Olive verdi ripiene di carne, fritte"
        },

        {"nome": "Frittura mista",
        "prezzo": "8,00€",
        "ingredienti": "Calamari, gamberi e verdure fritte"},
    ]



    
    return render_template(
        "starter.html",
        nome_pizzeria="290 grammi",
        starter=starter,
    )

@app.route("/bevande")

def pagine_bevande():
    bevande=[
        {"nome": "Coca-Cola",
         "prezzo": "2,50€",
         "ingredienti": "Bibita gassata"
         },

        {"nome": "Acqua naturale",
        "prezzo": "1,50€",
        "ingredienti": "Acqua naturale"
        },

        {"nome": "Birra artigianale",
        "prezzo": "4,00€",
        "ingredienti": "Birra prodotta localmente"},
    ]



    
    return render_template(
        "bevande.html",
        nome_pizzeria="290 grammi",
        bevande=bevande,
    )


@app.route("/contatti")

def pagine_contatti():

    orari=[
        {"giorno": "Lunedì",
         "orario": "Chiuso"
         },

        {"giorno": "Martedì",
        "orario": "12:00 - 22:00"
        },

        {"giorno": "Mercoledì",
        "orario": "12:00 - 22:00"},

        {"giorno": "Giovedì",
        "orario": "12:00 - 22:00"},

        {"giorno": "Venerdì",
        "orario": "12:00 - 23:00"},

        {"giorno": "Sabato",
        "orario": "12:00 - 23:00"},

        {"giorno": "Domenica",
        "orario": "12:00 - 22:00"},
          
    ]

    messaggio_wa= quote("ciao 290 grammi; vorrei prenotare un tavolo!")
    whatsapp_url = f"https://wa.me/393888718146?text={messaggio_wa}"

    indirizzo_maps = "290 grammi, Via Enrico Fioretti, 5, 83100 Avellino AV"
    maps_url = f"https://www.google.com/maps/search/?api=1&query={quote_plus(indirizzo_maps)}"
    
    return render_template(
        "contatti.html",
        nome_pizzeria="290 grammi",
        orari=orari,
        whatsapp_url=whatsapp_url,
        maps_url=maps_url
    )





if __name__=="__main__":
    app.run(host="0.0.0.0", port=5000,debug=True)



