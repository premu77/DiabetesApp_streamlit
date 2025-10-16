import streamlit as st
import numpy as np

from diabetes import predict_diabetes

st.title('diabetes prediction APP')
st.write('check your diabetes here:')

st.header('Enter your Data')
glucose = st.number_input('Glucose:',0,500)
dfp = st.number_input('DFP:',0,15)
age = st.number_input('Age:',10,100)



if st.button('Predict'):
    to_predict = np.array([[glucose,dfp,age]])

    result = predict_diabetes(to_predict)
    print(result[0])

    if result[0]== 0:
        st.success('No chamce of Diabetes')
        st.balloons()
    else:
        st.warning('chance of diabetes. see your doctor')
