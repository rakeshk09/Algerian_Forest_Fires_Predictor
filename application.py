import pickle
from flask import Flask,jsonify,render_template,request
import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler

application = Flask(__name__)
app=application

ridge=pickle.load(open("models/ridge.pkl","rb"))
scaler=pickle.load(open("models/scaler.pkl","rb"))

@app.route('/')
def index():
    return render_template("index.html")

@app.route('/predict',methods=['GET','POST'])
def prediction():
    if request.method=='GET':
        return render_template("home.html")
    else:
        Temperature=float(request.form.get('Temperature'))
        RH=float(request.form.get('RH'))
        Ws=float(request.form.get('Ws'))
        Rain=float(request.form.get('Rain'))
        FFMC=float(request.form.get('FFMC'))
        DMC=float(request.form.get('DMC'))
        ISI=float(request.form.get('ISI'))
        Classes=float(request.form.get('Classes'))
        Region=float(request.form.get('Region'))
        scaled_data=scaler.transform([[Temperature,RH,Ws,Rain,FFMC,DMC,ISI,Classes,Region]])
        result=ridge.predict(scaled_data)

        return render_template("home.html",results=result[0])

if __name__ == '__main__':
    app.run(debug=True)
