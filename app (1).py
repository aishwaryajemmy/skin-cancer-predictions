
import streamlit as st
import pickle
import numpy as np

model = pickle.load(open('skin_cancer_model.pkl','rb'))

st.title('Skin Cancer Prediction App')

age = st.number_input('Age', min_value=1)

size = st.number_input('Lesion Size (mm)', min_value=1)

color = st.selectbox(
    'Lesion Color',
    ['Light','Dark']
)

color_value = 0 if color=='Light' else 1

if st.button('Predict'):
    data = np.array([[age,size,color_value]])
    prediction = model.predict(data)

    if prediction[0] == 1:
        st.error('Possible Skin Cancer')
    else:
        st.success('Low Risk')
