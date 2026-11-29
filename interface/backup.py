from time import sleep
from math import floor
import streamlit as st
#import tailwind as tw
from classes.db_manager import db_manager as db
from classes.email_manager import email_manager

file_path = './data/db.db'

st.title('Backup')

with st.container(border=True):
    st.subheader('Exportar bando de dados')
    st.write('Clique no botão abaixo para salvar o banco de dados no seu computador')
#    to_email = st.text_input('Digite seu e-mail')
#    send_mail = st.button('Enviar e-mail')
    fp = open(file_path,'rb')
    st.download_button('Download DB',fp,mime='db')
#    if(send_mail and to_email != ''):
#        try:
#            email_manager().send_email(to_email,'Backup Banco de Dados',file_path)
#            st.write(f'E-mail enviado para {to_email}')
#        except:
#            st.write('Algo de errado aconteceu')


with st.container(border=True):
    st.subheader('Importar bando de dados')
    st.write('Selecione o arquivo do banco de dados para importar')
    st.file_uploader('Selecione o arquivo')
    st.button('Enviar DB')