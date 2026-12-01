import streamlit as st
from time import sleep
from classes.db_manager import db_manager as db

st.session_state['register_item'] = False
st.session_state['edit_item'] = False
st.session_state['register_ability'] = False
st.session_state['edit_ability'] = False

def registerInteraction(interactionTitle, interactionDesc, characterName):
    st.session_state['register_form'] = True
    if (interactionTitle != '' and interactionDesc != '' and st.session_state['register_form']):
        try:
            db().createInteraction(interactionTitle, interactionDesc, characterName)
            st.write('Cadastro de interação social concluído!')
            st.toast('Cadastro de interação social concluído!')
            st.toast('Cadastro de interação social concluído!')
        except:
            st.toast('Algo de errado aconteceu.')
    sleep(1)
    st.session_state['register_interaction'] = False
    st.switch_page('interface/view_sheets.py')

def editInteraction(oldInteractionTitle, newinteractionTitle, newinteractionDesc, characterName):
    st.session_state['register_form'] = True
    if (oldInteractionTitle != '' and newinteractionTitle != '' and newinteractionDesc != '' and st.session_state['register_form']):
        try:
            db().update_Interaction(oldInteractionTitle,newinteractionTitle,newinteractionDesc,characterName)
            st.write('Atualização de interação social concluído!')
            st.toast('Atualização de interação social concluído!')
            st.toast('Atualização de interação social concluído!')
        except:
            st.toast('Algo de errado aconteceu.')
    sleep(1)
    st.session_state['register_interaction'] = False
    st.switch_page('interface/view_sheets.py')

if(st.session_state['register_interaction']):
    st.title(f'Registrar Interação Social para {st.session_state['character_name']}')
#            st.session_state['register_pressed'] = True
    with st.form('register_interaction_form'):
        character_name = st.session_state['character_name'] 
        interaction_title = st.text_input('Título da Interação', placeholder='Título da Interalçai', key='interaction_title')
        interaction_desc = st.text_area('Descrição da Interação', placeholder='Descrição da Interação', key='interaction_desc')
        st.session_state['register_interaction'] = True 
        if st.form_submit_button(label='Registrar'):
            registerInteraction(interaction_title, interaction_desc, character_name)

elif(st.session_state['edit_interaction']):
    character_name = st.session_state['character_name']
    edit_interaction_title = ''
    edit_interaction_desc = ''
    st.title(f'Selecione uma Interação Social de {st.session_state['character_name']} para editar')
    interactions_titles = []
    for interaction in st.session_state['interactions_by_character']:
        interactions_titles.append(interaction['titulo'])
    selected_interaction = st.selectbox('Selecione uma Interação',interactions_titles,placeholder='Selecione uma Interação',index=None)

    if (not selected_interaction):
        st.write('Nenhuma interação selecionada')

    elif(selected_interaction):
        for interaction in st.session_state['interactions_by_character']:
            if (selected_interaction in interaction['titulo']):
                edit_interaction_title = interaction['titulo']
                edit_interaction_desc = interaction['desc']

        with st.form('edit_interaction_form'):
            new_interaction_title = st.text_input('Título da Interação', value=edit_interaction_title, placeholder='Título da Interação')
            new_interaction_desc = st.text_area('Descrição da Interação', value=edit_interaction_desc, placeholder='Descrição da Interação')
            if st.form_submit_button(label='Editar Interação'):
                st.session_state['edit_interaction'] = True
                editInteraction(edit_interaction_title, new_interaction_title, new_interaction_desc, character_name)

    else:
        st.write('Ocorreu um erro. Contate o administrador do sistema.')


else:
    st.title("Ops!")
    st.write('Para registrar uma Interação Social, primeiro selecione um personagem no **Visualizador de fichas** e clique no botão **Cadastrar nova Interação**.')