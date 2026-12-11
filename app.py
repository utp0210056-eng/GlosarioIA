from collections import deque
from flask import request
from flask import Flask, render_template

app = Flask(__name__)


conceptos = [
    {
        "nombre": "Inteligencia Artificial (IA)",
        "categoria": "Fundamentos",
        "libro": "Rama de las ciencias computacionales preocupada por la automatización de la conducta inteligente.",
        "ibm": "Tecnología que permite a computadoras y máquinas simular capacidades humanas como aprendizaje, comprensión, resolución de problemas, toma de decisiones, creatividad y autonomía.",
        "salesforce": "Tecnología que permite que las máquinas realicen actividades asociadas con la inteligencia humana, como aprender, razonar y resolver problemas."
    },

    {
        "nombre": "IA Débil (ANI)",
        "categoria": "Tipos de IA",
        "libro": "No abordado directamente en la fuente consultada.",
        "ibm": "También conocida como inteligencia artificial estrecha, está entrenada y enfocada para realizar tareas específicas.",
        "salesforce": "Se refiere a sistemas de inteligencia artificial diseñados para realizar tareas específicas dentro de un ámbito determinado."
    },

    {
        "nombre": "IA Fuerte (AGI)",
        "categoria": "Tipos de IA",
        "libro": "No abordado directamente en la fuente consultada.",
        "ibm": "Concepto de una inteligencia artificial con capacidades generales comparables con las humanas y capaz de desenvolverse en diferentes tipos de tareas.",
        "salesforce": "Concepto teórico de una inteligencia artificial capaz de aprender, comprender y realizar diferentes tareas intelectuales de manera semejante a un ser humano."
    },

    {
        "nombre": "Superinteligencia Artificial (ASI)",
        "categoria": "Tipos de IA",
        "libro": "No abordado directamente en la fuente consultada.",
        "ibm": "Concepto hipotético de una inteligencia artificial que superaría las capacidades intelectuales y cognitivas humanas.",
        "salesforce": "Concepto teórico de una inteligencia artificial cuyas capacidades superarían ampliamente la inteligencia humana."
    },

    {
        "nombre": "Agente inteligente",
        "categoria": "Fundamentos",
        "libro": "Ente capaz de percibir su entorno a través de sensores y actuar sobre él.",
        "ibm": "Programa autónomo capaz de realizar tareas y alcanzar objetivos utilizando las herramientas que tiene disponibles.",
        "salesforce": "Los agentes de IA pueden actuar de forma autónoma para ayudar a realizar tareas y procesos."
    },

    {
        "nombre": "Machine Learning",
        "categoria": "Aprendizaje automático",
        "libro": "El libro aborda sistemas con capacidad de aprendizaje principalmente dentro del enfoque sub-simbólico.",
        "ibm": "Permite crear modelos mediante algoritmos entrenados con datos para realizar predicciones o tomar decisiones.",
        "salesforce": "Permite a las computadoras aprender a partir de datos y mejorar su desempeño sin ser programadas explícitamente para cada situación."
    },

    {
        "nombre": "Deep Learning",
        "categoria": "Aprendizaje automático",
        "libro": "No abordado directamente en la fuente consultada.",
        "ibm": "Subconjunto del machine learning que utiliza redes neuronales profundas formadas por múltiples capas.",
        "salesforce": "Área de la inteligencia artificial basada en redes neuronales artificiales con múltiples capas para realizar tareas complejas."
    },

    {
        "nombre": "Red neuronal artificial",
        "categoria": "Redes neuronales",
        "libro": "El enfoque sub-simbólico puede obtener aprendizaje a nivel individual imitando el cerebro mediante redes neuronales.",
        "ibm": "Sistema inspirado en la estructura y funcionamiento del cerebro humano, formado por capas interconectadas de nodos.",
        "salesforce": "Tecnología inspirada en el funcionamiento del cerebro que permite encontrar relaciones y patrones dentro de los datos."
    },

    {
        "nombre": "Aprendizaje supervisado",
        "categoria": "Aprendizaje automático",
        "libro": "No abordado directamente en la fuente consultada.",
        "ibm": "Método de aprendizaje automático que utiliza datos etiquetados para entrenar algoritmos y realizar clasificaciones o predicciones.",
        "salesforce": "No abordado directamente en la fuente consultada."
    },

    {
        "nombre": "Aprendizaje no supervisado",
        "categoria": "Aprendizaje automático",
        "libro": "No abordado directamente en la fuente consultada.",
        "ibm": "Método que trabaja con datos no etiquetados para descubrir patrones, agrupaciones o relaciones existentes en ellos.",
        "salesforce": "No abordado directamente en la fuente consultada."
    },

    {
        "nombre": "Aprendizaje por refuerzo",
        "categoria": "Aprendizaje automático",
        "libro": "No abordado directamente en la fuente consultada.",
        "ibm": "Método de aprendizaje en el que un sistema aprende mediante prueba y error utilizando recompensas.",
        "salesforce": "No abordado directamente en la fuente consultada."
    },

    {
        "nombre": "Inferencia",
        "categoria": "Razonamiento",
        "libro": "Se relaciona con la obtención de conclusiones racionales a partir de premisas y conocimientos disponibles.",
        "ibm": "Proceso mediante el cual un modelo entrenado utiliza lo aprendido para generar una predicción o resultado.",
        "salesforce": "Proceso mediante el cual un sistema de IA utiliza un modelo para producir resultados a partir de nuevos datos."
    },

    {
        "nombre": "Representación simbólica",
        "categoria": "Representación del conocimiento",
        "libro": "Utiliza representaciones simbólicas basadas en un número finito de primitivas y reglas para la manipulación de símbolos.",
        "ibm": "No abordado directamente en la fuente consultada.",
        "salesforce": "No abordado directamente en la fuente consultada."
    },

    {
        "nombre": "Representación sub-simbólica",
        "categoria": "Representación del conocimiento",
        "libro": "Utiliza representaciones numéricas o sub-simbólicas del conocimiento.",
        "ibm": "No abordado directamente con esta denominación en la fuente consultada.",
        "salesforce": "No abordado directamente con esta denominación en la fuente consultada."
    },

    {
        "nombre": "Algoritmos evolutivos",
        "categoria": "Algoritmos",
        "libro": "Son algoritmos basados en la evolución que puede darse a nivel de un individuo, una población de manera biológica o cultural.",
        "ibm": "No abordado directamente en la fuente consultada.",
        "salesforce": "No abordado directamente en la fuente consultada."
    },

    {
        "nombre": "Algoritmos genéticos",
        "categoria": "Algoritmos",
        "libro": "Se relacionan con el aprendizaje a nivel de especie mediante la imitación de procesos evolutivos.",
        "ibm": "No abordado directamente en la fuente consultada.",
        "salesforce": "No abordado directamente en la fuente consultada."
    },

    {
        "nombre": "Sistemas expertos",
        "categoria": "Sistemas de IA",
        "libro": "Sistemas desarrollados para resolver problemas concretos utilizando conocimiento especializado. El libro menciona Dendral y Mycin.",
        "ibm": "Se consideran parte del desarrollo histórico de la inteligencia artificial.",
        "salesforce": "Sistemas de inteligencia artificial diseñados para utilizar conocimiento especializado en la resolución de problemas específicos."
    },

    {
        "nombre": "Visión por computadora",
        "categoria": "Aplicaciones de IA",
        "libro": "No se utiliza directamente este término en las primeras páginas consultadas.",
        "ibm": "Campo de la inteligencia artificial que permite a las computadoras obtener información significativa a partir de imágenes y otros datos visuales.",
        "salesforce": "Permite a sistemas de IA analizar y comprender imágenes y videos para realizar tareas como identificación y detección de objetos."
    },

    {
        "nombre": "Inteligencia Artificial generativa",
        "categoria": "IA Generativa",
        "libro": "No abordado directamente en la fuente consultada.",
        "ibm": "Tipo de inteligencia artificial capaz de crear contenido nuevo, como texto, imágenes, audio, video y código.",
        "salesforce": "Tipo de inteligencia artificial que puede crear contenido nuevo a partir de los datos y patrones aprendidos."
    },

    {
        "nombre": "Modelo de Lenguaje Grande (LLM)",
        "categoria": "IA Generativa",
        "libro": "No abordado directamente en la fuente consultada.",
        "ibm": "Modelo de inteligencia artificial entrenado con grandes cantidades de datos y especialmente utilizado para aplicaciones relacionadas con el lenguaje.",
        "salesforce": "Modelo entrenado con grandes cantidades de texto que puede comprender y generar lenguaje."
    },

    {
    "nombre": "Sistemas inteligentes",
    "categoria": "Sistemas de IA",
    "libro": "Sistemas capaces de presentar comportamientos asociados con la inteligencia, como razonar, aprender, resolver problemas y actuar de acuerdo con la información disponible.",
    "ibm": "Sistemas que utilizan tecnologías de inteligencia artificial para analizar información, aprender de los datos y realizar tareas que normalmente requieren capacidades humanas.",
    "salesforce": "Sistemas que emplean inteligencia artificial para utilizar datos, automatizar procesos y realizar tareas o tomar acciones de manera inteligente."
    }
    
]


@app.route("/")
def inicio():
    return render_template("inicio.html")

@app.route("/ia")
def ia():
    return render_template("ia.html")

@app.route("/glosario")
def glosario():
    return render_template("index.html", conceptos=conceptos)

@app.route("/ensayo")
def ensayo():
    return render_template("ensayo.html")

@app.route('/reconocimiento')
def reconocimiento():
    return render_template('reconocimiento.html')


@app.route("/clasificacion")
def clasificacion():
    return render_template("clasificacion.html")


@app.route("/linea-tiempo")
def linea_tiempo():
    return render_template("linea_tiempo.html")


grafo = {'A':['B','C'],'B':['D','E'],'C':['F'],'D':[],'E':[],'F':[]}
def bfs(inicio, objetivo):
    cola = deque([(inicio,[inicio])]); vistos = {inicio}; explorados = []
    while cola:
        nodo, ruta = cola.popleft(); explorados.append(nodo)
        if nodo == objetivo: return ruta, explorados
        for vecino in grafo[nodo]:
            if vecino not in vistos:
                vistos.add(vecino); cola.append((vecino,ruta+[vecino]))
    return [], explorados
@app.route('/algoritmos-busqueda', methods=['GET','POST'])
def algoritmos_busqueda():
    origen = request.form.get('origen','A'); destino = request.form.get('destino','F')
    if origen not in grafo or destino not in grafo: return 'Nodo inválido', 400
    ruta, explorados = bfs(origen,destino)
    return render_template("algoritmos.html", grafo=grafo, origen=origen, destino=destino, ruta=ruta, explorados=explorados)

if __name__ == "__main__":
    app.run(debug=True)