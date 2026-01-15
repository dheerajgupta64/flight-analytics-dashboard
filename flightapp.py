import streamlit as st
from dbhelper import Db
import plotly.graph_objects as go
import plotly.express as px

db = Db()

st.sidebar.title('Flight Analytics')

user_option = st.sidebar.selectbox('Menu',['Select one','Check Flights','Analytics'])

if user_option == 'Check Flights':
    st.title('Check Flights')

    col1,col2 = st.columns(2)
    city = db.fetch_city_names()

    with col1:
        source = st.selectbox('Source',sorted(city))
    
    with col2:
        destination = st.selectbox('Destination',city)

    if st.button('Search'):
        result = db.fetch_all_flights(source,destination)
        st.dataframe(result)

elif user_option == 'Analytics':
    st.title('Analytics')

    airline,frequency = db.fetch_airline_frequency()
    fig = go.Figure(
        go.Pie(
            labels=airline,
            values=frequency,
            hoverinfo='label+percent',
            textinfo='value'
        )
    )
    st.header("pie chart")
    st.plotly_chart(fig)

    city,no = db.busy_airport()
    fig = px.bar(
        x=city,
        y=no
    )
    st.plotly_chart(fig,theme='streamlit',use_container_width=True)

    date,no=db.daily_frequency()
    fig = px.line(
        x=date,
        y=no
    )
    st.plotly_chart(fig,theme='streamlit',use_container_width=True)


else:
    st.title('Tell About The Project')