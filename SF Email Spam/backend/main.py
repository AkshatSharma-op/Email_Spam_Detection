from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import os
import regex as re

app=FastAPI()
models={}
direc='models'
for file in os.listdir(direc):
    model_name=file.replace('.pkl','')
    models[model_name]=joblib.load(os.path.join(direc,file))
    
class Var(BaseModel):
    text:str
    model_name:str

# def preprocess(t):
#     t = t.lower()
#     t = re.sub(r'http\S+|www\.\S+', '', t)
#     t = re.sub(r'<.*?>', '', t)
#     t = re.sub(r'\S+@\S+', '', t)
#     t = re.sub(r'\d+', '<NUM>', t)
#     t = re.sub(r'[_]', ' ', t)
#     t = re.sub(r'\s+', ' ', t).strip()
#     return t

@app.post('/predict')
def pred(msg:Var):
    if msg.model_name not in models:
        return{'Message':'Model name not valid'}
    else:
        model=models[msg.model_name]
        pred=model.predict([msg.text])[0]
        result='Ham' if pred==0 else 'Spam' if pred==2 else 'Phishing'
        return {'Model used':msg.model_name,'Prediction':result}
        
    