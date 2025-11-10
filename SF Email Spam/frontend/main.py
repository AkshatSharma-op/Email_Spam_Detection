import streamlit as st
import requests as req
import time 

st.set_page_config(page_title='Spam Classifier App',layout='wide')
st.sidebar.title('Navigation')
sec=st.sidebar.radio('Navigate to: ',['Label Counts','Before Preprocessing','After Preprocessing','Word Cloud','Predictions'],index=0)
if sec == 'Label Counts':
    st.title('Label Counts: Spam/Ham/Phishing')
    col1,col2,col3=st.columns([1,3,1])
    with col2:
        st.image("graphs\label_counts.png",caption="Distribution of Labels",width=450)
elif sec=='Before Preprocessing':
    st.title('Top 20 Most Frequent Words Before Preprocessing')
    col1,col2,col3=st.columns([1,3,1])
    with col2:
        st.image("graphs/before_clean.png",caption='Top 20 Most Frequent Words',width=450)
elif sec=='After Preprocessing':
    st.title('Top 20 Most Frequent Words After Preprocessing')
    col1,col2,col3=st.columns([1,3,1])
    with col2:
        st.image("graphs/after_clean.png",caption='Top 20 Most Frequent Words',width=450)
elif sec=='Word Cloud':
    st.title('Comparision of Frequency of Words After and Before Preprocessing')
    # col1,col2,col3=st.columns([1,3,1])
    # with col2:
    st.image("graphs/word_cloud.png",caption='Word Cloud Comparision',width=900)
elif sec=='Predictions':
    st.title('Spam / Ham / Phishing Prediction')
    text=st.text_area('Write the Email here: ')
    st.subheader('Select The Model: ')
    models_ava=["Multinomial_NB","Logistic_Regression","Linear_SVC","XGBoost","Random_Forest_Classifier"]
    selected_mod=st.radio('Choose The Model: ',models_ava,horizontal=True)
    if st.button('Predict'):
        if text.strip()=='':
            st.warning('Please Enter The Email')
        else:
            with st.spinner('Contacting FastAPI backend...'):
                url= "http://127.0.0.1:8000/predict"
                data={'text':text,'model_name':selected_mod}
                response=req.post(url,json=data)
                if response.status_code==200:
                    result=response.json()
                    st.success(f"The Prediction of the Email Text Using **{result['Model used'].upper()}** model is **{result['Prediction'].upper()}**")
                else:
                    st.error('Could not connect to backend')
    