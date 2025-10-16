import streamlit as st

#text
st.title('Streamlit Application')
st.header('Streamlit Application')
st.markdown('Streamlit Application')
st.write('Streamlit Application')
st.image('img1.jpeg', caption = " beautiful view")


# input widgets
st.button('predict')
st.radio('select option:',['male','female'])
st.checkbox('Yes','No')
st.multiselect('choose a planet',['jupiter','mars','neptune'])
st.select_slider('pick a mark',['bad','good','verygood'])
st.slider('pick a number',0,50)

# for input

age = st.number_input('enter your age:',1, 100, 40)

# age = st.number-input('text',min_val,max_val,default_val)

st.balloons()
st.progress(10)