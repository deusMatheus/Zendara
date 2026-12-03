from time import sleep
from math import floor
import streamlit as st
import os
#import tailwind as tw
from classes.db_manager import db_manager as db
from classes.email_manager import email_manager

if 'backup' not in st.session_state:
    st.session_state['backup'] = False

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
    uploaded_file = st.file_uploader('Selecione o arquivo',type='db')
    upload_file_button = st.button('Enviar DB')
    if(upload_file_button and upload_file_button is not None):
        st.session_state['backup'] = True
        bytes_data = uploaded_file.read()
#        print(uploaded_file.name)
        full_file_name = './data/' + uploaded_file.name
        print(full_file_name)
        with open(os.path.join('./data/',uploaded_file.name),'wb') as f:
            f.write(bytes_data)
#        print(f)
        try:
            db().copy_import_file_into_db(full_file_name)
            st.write('Aguarde...!')
            st.toast('Aguarde...!')
            st.toast('Aguarde...!')

#            st.session_state['characters_list'] = db().select_values("*",'character_sheets')
            st.session_state['abilities_categories_list'] = db().select_values("*",'abilities_categories')
            st.session_state['abilities_list'] = db().select_values("*",'abilities')
            st.session_state['conditions'] = db().list_conditions()
#            st.session_state['characters_list'] = db().select_valid_characters()

            st.session_state['backup'] = False
        except:
            st.toast('Algo de errado aconteceu.')
            st.session_state['backup'] = False
        sleep(5)
        st.switch_page('interface/view_sheets.py')
