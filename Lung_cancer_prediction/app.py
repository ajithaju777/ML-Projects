import streamlit as st
import pickle
from PIL import Image
import pymysql
import os
from dotenv import load_dotenv
load_dotenv()

conn=pymysql.connect( host=os.getenv("DB_HOST"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    database=os.getenv("DB_NAME"))
cursor=conn.cursor()
def main():
    st.title(':red[DIABETIC PATIENT PREDICTION]')
    img = Image.open('diabetic.jpg')
    st.image(img, width=800)
    Pregnancies=st.number_input('pregnancies:')
    Glucose=st.number_input('glucose:')
    BP=st.number_input('blood pressure:')
    SkinT=st.number_input('skin thickness:')
    Insulin=st.number_input('insulin:')
    BMI=st.number_input('BMI:')
    DPF=st.number_input('DiabetesPedigreeFunction')
    Age=st.number_input('age :')
    feature=[Pregnancies,Glucose,BP,SkinT,Insulin,BMI,DPF,Age]
    model = pickle.load(open('knn_diabetics.sav', 'rb'))
    scaler = pickle.load(open('scaler_diabetics.sav', 'rb'))
    predict = st.button('predict')
    if predict:
        result = model.predict(scaler.transform([feature]))
        result = int(result[0])
        if result == 0:
            st.write('not diabetic patient')
        else:
            st.write('diabetic patient')

        query="""
         insert into prediction_history(pregnancies,glucose,bp,skintickness,insulin,bmi,dpf,age,result)
         values(%s,%s,%s,%s,%s,%s,%s,%s,%s)
         """
        values=(Pregnancies,Glucose,BP,SkinT,Insulin,BMI,DPF,Age,result)
        cursor.execute(query,values)
        conn.commit()

        st.success('data saved successfully')


main()
cursor.close()
conn.close()
