import sqlite3
import pandas as pd
import os
import datetime

class db_manager:

    def __init__(self):
        self.home_dir = os.path.expanduser('~')
#        self.app_dir = '.zendara'
#        self.full_app_dir = os.path.join(self.home_dir, self.app_dir)
        self.database_name = 'db.db'
        self.full_app_dir = os.path.join('./data/', self.database_name)
#        self.full_database_path = os.path.join(self.full_app_dir, self.database_name) # Este pega o arquivo db.db em /home/.zendara
        self.full_database_path = os.path.join('./data/', self.database_name) # Este pega o arquivo do projeto em /data/
        if (not self.test_app_dir()):
            self.create_app_dir()
#            self.create_database()
            self.connection = sqlite3.connect(self.full_database_path)
            self.cursor = self.connection.cursor()
            self.create_all_tables()
        else:
            self.connection = sqlite3.connect(self.full_database_path)
            self.cursor = self.connection.cursor()                        

#    def executescript_function_test (self):        -       Testar em outro momento futuro
#        with open ('dump.sql', 'w') as f:
#            for line in self.connection.iterdump():
#                f.write(line)
#                
#        self.cursor.execute(f'cat dump.sql | sqlite3 my_database.db')
#        print(self.connection)
#        print(f)
#        self.connection.close()
## TESTAR ISSO AQUI NA VERSÃO PARA WINDOWS! 

#################################
#           TESTE FUNÇÃO BACKUP
#           https://docs.python.org/pt-br/3.8/library/sqlite3.html
    def backup_function_test_progress(self,status,remaining,total): # 
        print(f'{status} - Copied {total-remaining} of {total} pages...')

    def backup_function_test(self):
#       self.connection = sqlite3.connect('existing_db.db')
        bck = sqlite3.connect('backup.db')
        with bck:
            self.connection.backup(bck,pages=1,progress=self.backup_function_test_progress)
        bck.close()
        self.connection.close()
#################################

    def copy_import_file_into_db(self,importFile):
        copy = sqlite3.connect(importFile)
        with self.connection:
            copy.backup(self.connection,pages=1,progress=self.backup_function_test_progress)
        self.connection.close()
        copy.close()

    def test_app_dir(self):
        if os.path.exists(self.full_app_dir):
            return True
        return False

    def create_app_dir(self):
        os.makedirs(self.full_app_dir)
        f = open(self.full_database_path, 'x')
        f.close()
        print(f'Creating folder at "{self.full_app_dir}"')
        print(f"Creating database at {self.full_database_path}")
        return True
#        print(f'Folder already exists at {self.full_app_dir}')
#        return False

    def create_database(self):
        if not os.path.isfile(self.full_database_path):
            f = open(self.full_database_path, 'x')
            f.close()
            print(f"Creating database at {self.full_database_path}")

            return True
        print(f"Database exists at {self.full_database_path}")
        return False
            

    def get_columns_table(self, tableName):
        return self.cursor.execute(f'PRAGMA table_info({tableName})')
        
    def create_table (self, table_name, values_tuple):
        self.cursor.execute(f'CREATE TABLE {table_name} {values_tuple}')
        self.connection.commit()

    def insert_values(self, table_name, values_list):
        for value_string in values_list:
            self.cursor.execute(f"""INSERT INTO {table_name} VALUES {value_string}""")
        self.connection.commit()

    def delete_all_tables(self):
        self.cursor.execute('DROP TABLE users')
        self.cursor.execute('DROP TABLE character_sheets')
        self.cursor.execute('DROP TABLE abilities_categories')
        self.cursor.execute('DROP TABLE abilities')
        self.cursor.execute('DROP TABLE equipement')
        self.cursor.execute('DROP TABLE conditions')
        self.cursor.execute('DROP TABLE interactions')                
        self.connection.commit()

    def create_all_tables(self):
        self.create_table('users','(username, password, name, privilege)')
        self.create_table('character_sheets','(character_name, character_species, character_job, character_xp, max_hp, current_hp, strength_score, agility_score, logic_score, spirituality_score, movement_speed, defense_score, list_of_conditions, disabled_at)')
        self.create_table('abilities_categories',('(character_id, category_name)'))
        self.create_table('abilities','(character_id, ability_category_id, ability_name, ability_description)')
        self.create_table('equipement','(character_id, equip_category, equip_name, equip_description)')
        self.create_table('conditions','(condition_name, condition_description)')
        self.create_table('interactions','(character_id, title, description)')
        self.import_conditions()

    def select_values(self, columns_string, table_name):
        return self.cursor.execute(f'SELECT {columns_string} FROM {table_name}').fetchall()

    def select_valid_characters(self):
        return self.cursor.execute(f'SELECT * FROM character_sheets WHERE disabled_at = "never"').fetchall()
    

    def select_values_where(self, columns_string, column_where, table_name, value_where):
        return self.cursor.execute(f'SELECT {columns_string} FROM {table_name} WHERE {column_where} = {value_where};').fetchall()

    def reset_all(self):
        self.delete_all_tables()
        self.create_all_tables()

    def list_abilities_categories_by_character(self, characterName):
        character_id = self.cursor.execute(f'SELECT rowid FROM character_sheets WHERE character_name = "{characterName}"').fetchall()[0][0]
        list_of_categories_unformated = self.cursor.execute(f'SELECT category_name FROM abilities_categories WHERE character_id = "{character_id}"').fetchall()
        list_of_categories_formated = []
        for category in list_of_categories_unformated:
            list_of_categories_formated.append(category[0])
        return list_of_categories_formated

    def list_abilities_categories_by_character(self, characterName):
        character_id = self.get_character_id_by_name(characterName)
        return self.cursor.execute(f'SELECT category_name FROM abilities_categories WHERE character_id = "{character_id}"').fetchall()

    def list_abilities_by_character(self, characterName):
        character_id = self.get_character_id_by_name(characterName)
        list_of_abilities_unformated = self.cursor.execute(f'SELECT ability_category_id, ability_name, ability_description FROM abilities WHERE character_id = "{character_id}"').fetchall()
        list_of_categories_ids = []
        list_of_categories_names = []
        for ability in list_of_abilities_unformated:
            if(ability[0] not in list_of_categories_ids):
                list_of_categories_ids.append(ability[0])
                list_of_categories_names.append(self.get_ability_category_by_id(ability[0]))

        list_of_abilities_formatted = []
        for i in range (len(list_of_categories_ids)):
            for ability in list_of_abilities_unformated:
                if list_of_categories_ids[i] == ability[0]:
                    ability_dict = {
                            'categoria': list_of_categories_names[i],
                            'habilidade':
                            {
                                'nome': f'{ability[1]}',
                                'desc': f'{ability[2]}'
                            }
                        }
                    list_of_abilities_formatted.append(ability_dict)

        return list_of_abilities_formatted

    def list_interactions_by_character(self, characterName):
        character_id = self.get_character_id_by_name(characterName)
        list_of_abilities_unformated = self.cursor.execute(f'SELECT title, description FROM interactions WHERE character_id = "{character_id}"').fetchall()
        list_of_interactions_formated = []
        for interaction in list_of_abilities_unformated:
            interaction_dict = {
                'titulo': interaction[0],
                'desc': interaction[1]
            }
            list_of_interactions_formated.append(interaction_dict)
        return list_of_interactions_formated

    def list_items_by_character (self, characterName):
        character_id = self.get_character_id_by_name(characterName)
        list_of_items_unformatted = self.cursor.execute(f'SELECT equip_category, equip_name, equip_description FROM equipement WHERE character_id = "{character_id}"').fetchall()
        list_of_items_formatted = []
        for item in list_of_items_unformatted:
            list_of_items_formatted.append({
                'categoria': item[0],
                'item':{
                    'nome': item[1],
                    'desc': item[2]
                }
            })
        return list_of_items_formatted

    def list_conditions(self):
        unformated_conditions = self.cursor.execute('SELECT * FROM conditions').fetchall()
        formated_conditions = []
        for condition in unformated_conditions:
            formated_conditions.append({
                'nome': condition[0],
                'desc': condition[1]
            })
        return formated_conditions

    def get_ability_category_by_id (self, abilityCategoryId):
        return self.cursor.execute(f'SELECT category_name FROM abilities_categories WHERE rowid = {abilityCategoryId}').fetchall()[0][0]

    def get_ability_category_id_by_name (self,abilityCategoryName):
        return self.cursor.execute(f'SELECT rowid FROM abilities_categories WHERE category_name = "{abilityCategoryName}"').fetchall()[0][0]

    def get_ability_category_id_by_name_and_charid(self,abilityCategoryName, characterId):
        return self.cursor.execute(f'SELECT rowid FROM abilities_categories WHERE category_name = "{abilityCategoryName}" AND character_id = "{characterId}"').fetchall()[0][0]

    def get_character_id_by_name (self, characterName):
        return self.cursor.execute(f'SELECT rowid FROM character_sheets WHERE character_name = "{characterName}"').fetchall()[0][0]

    def get_item_id_by_name_and_charid (self, itemName, characterId):
        return self.cursor.execute(f'SELECT rowid FROM equipement WHERE character_id = "{characterId}" and equip_name = "{itemName}"').fetchall()[0][0]

    def get_interaction_id_by_title_and_charid(self, oldInteractionName, character_id):
        return self.cursor.execute(f'SELECT rowid FROM interactions WHERE character_id = "{character_id}" and title = "{oldInteractionName}"').fetchall()[0][0]

    def get_ability_id_by_name_and_charid(self, abilityName, characterId):
        return self.cursor.execute(f'SELECT rowid FROM abilities WHERE character_id = "{characterId}" and ability_name = "{abilityName}"').fetchall()[0][0]

    def update_character_atributes (self, characterName, hpScore, strengthScore, agilityScore, logicScore, spiritualityScore, movementSpeed, xp, defenseScore):
        character_id = self.get_character_id_by_name(characterName)
        max_hp = self.cursor.execute(f'SELECT max_hp FROM character_sheets WHERE rowid = {character_id}').fetchall()[0][0]
        if(int(hpScore) > int(max_hp)):
            self.cursor.execute(f'UPDATE character_sheets SET max_hp = "{hpScore}", current_hp="{hpScore}", strength_score = "{strengthScore}", agility_score = "{agilityScore}", logic_score = "{logicScore}", spirituality_score = "{spiritualityScore}", movement_speed = "{movementSpeed}", character_xp = "{xp}", defense_score = "{defenseScore}" WHERE rowid = {character_id}')
        else:
            self.cursor.execute(f'UPDATE character_sheets SET current_hp="{hpScore}", strength_score = "{strengthScore}", agility_score = "{agilityScore}", logic_score = "{logicScore}", spirituality_score = "{spiritualityScore}", movement_speed = "{movementSpeed}", character_xp = "{xp}", defense_score = "{defenseScore}" WHERE rowid = {character_id}')
        self.connection.commit()
        self.connection.close()

    def update_item(self, oldItemName, newItemName, newItemDesc, newItemCateg, characterName):
        character_id = self.get_character_id_by_name(characterName)
        item_id = self.get_item_id_by_name_and_charid(oldItemName, character_id)
        self.cursor.execute(f'UPDATE equipement SET equip_category = "{newItemCateg}", equip_name = "{newItemName}", equip_description = "{newItemDesc}" WHERE rowid = {item_id}')
        self.connection.commit()
        self.connection.close()

    def update_Interaction(self, oldInteractionName, newInteractionName, newInteractionDesc, characterName):
        character_id = self.get_character_id_by_name(characterName)
        interaction_id = self.get_interaction_id_by_title_and_charid(oldInteractionName, character_id)
        self.cursor.execute(f'UPDATE interactions SET title = "{newInteractionName}", description = "{newInteractionDesc}" WHERE rowid = {interaction_id}')
        self.connection.commit()
        self.connection.close()

    def update_ability(self, oldAbilityName, newAbilityName, newAbilityDesc, newAbilityCateg, characterName):
        character_id = self.get_character_id_by_name(characterName)
        ability_id = self.get_ability_id_by_name_and_charid(oldAbilityName, character_id)
        ability_category_id = self.get_ability_category_id_by_name_and_charid(newAbilityCateg, character_id)
        self.cursor.execute(f'UPDATE abilities SET ability_category_id = "{ability_category_id}", ability_name = "{newAbilityName}", ability_description = "{newAbilityDesc}" WHERE rowid = {ability_id}')
        self.connection.commit()
        self.connection.close()

    def create_character (self, characterName, characterSpecies, characterJob, maxHP, strengthScore, agilityScore, logicScore, spiritualityScore, movementSpeed):
        self.insert_values('character_sheets',[f'("{characterName}","{characterSpecies}","{characterJob}", "0", "{maxHP}", "{maxHP}", "{strengthScore}","{agilityScore}","{logicScore}","{spiritualityScore}","{movementSpeed}","0","none","never")'])
        character_id = self.get_character_id_by_name(characterName)
        list_of_categories = ["Vocação","Espécie","Encantamento","Habilidade","Magia","Perspicácia"]
        for category in list_of_categories:
            self.insert_values('abilities_categories',[f'("{character_id}","{category}")'])
#        self.insert_values('abilities_categories',[f'("{character_id}","Conhecimentos de Espécie")'])
#        self.insert_values('abilities_categories',[f'("{character_id}","Encantamento")'])
#        self.insert_values('abilities_categories',[f'("{character_id}","Habilidade")'])
#        self.insert_values('abilities_categories',[f'("{character_id}","Magia")'])
#        self.insert_values('abilities_categories',[f'("{character_id}","Peripécia")'])

    def create_ability (self, abilityName, abilityDesc, abilityCateg, characterName):
        character_id = self.get_character_id_by_name(characterName)
        ability_category_id = self.get_ability_category_id_by_name(abilityCateg)
        self.insert_values('abilities',[f'("{character_id}","{ability_category_id}","{abilityName}","{abilityDesc}")'])

    def createInteraction (self, interactionTitle, interactionDesc, characterName):
        character_id = self.get_character_id_by_name(characterName)
        self.insert_values('interactions',[f'("{character_id}","{interactionTitle}","{interactionDesc}")'])

    def create_item(self, itemName, itemDesc, itemCateg, characterName):
        character_id = self.get_character_id_by_name(characterName)
        self.insert_values('equipement',[f'("{character_id}","{itemCateg}","{itemName}","{itemDesc}")'])

    def delete_values(self,tableName, columnName, valueToDelete):
        self.cursor.execute(f'DELETE FROM {tableName} WHERE {columnName}={valueToDelete};')
        self.connection.commit()

    def import_conditions(self):
#        self.cursor.execute('DROP TABLE conditions')
#        self.create_table('conditions','(condition_name, condition_description)')
#        df = pd.read_excel('./data/condicoes.ods', engine='odf')
        df = pd.read_csv('./data/condicoes.csv')
        for i in range(len(df['Nome'])):
            self.insert_values('conditions',[f'("{df['Nome'][i]}","{df['Descrição'][i]}")'])
#            print(f"{df['Nome'][i]}")
#            print(f"{df['Descrição'][i]}")

    def disable_character(self, characterName, deactivationDate):
        character_id = self.get_character_id_by_name(characterName)
        self.cursor.execute(f'UPDATE character_sheets SET disabled_at = "{deactivationDate}" WHERE rowid = {character_id}')
        self.connection.commit()
        self.connection.close()

# -------------------------------
#db_manager().reset_all()
#db_manager().create_character('Bob','Ave','Químico','20','0','0','5','1','20')
#db_manager().insert_values('abilities',[f'("3","5","Ability Name Test","Ability Description Test")'])
# # -------------------------------

#print(db_manager().list_abilities_categories_by_character('Dracorina'))
#db_manager().list_abilities_by_character('Dracorina')

#db_manager().import_conditions()
#db_manager().import_conditions()

#print(str(datetime.datetime.now())[:19])
#db_manager().disable_character('99999999',str(datetime.datetime.now())[:19])

#db_manager().backup_function_test()
#db_manager().copy_import_file_into_db('backup.db')

#db_manager().reset_all()



#################################
##### Testar do front-end com essa função
# db_manager().copy_import_file_into_db('backup.db')
