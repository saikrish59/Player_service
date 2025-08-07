import sqlite3
from sqlalchemy import create_engine
from datetime import datetime
class PlayerService:
    def __init__(self):
        conn = sqlite3.connect("player.db")
        self.conn = conn
        self.cursor = conn.cursor()
        self.admin_ids=['admin1','admin2']
        self.columns = self.get_columns()

    def get_all_players(self, sort_by=None):

        query = "SELECT * FROM players"
        result = self.cursor.execute(query).fetchall()
        players = []
        for row in result:
            dic = self.convert_row_to_dict(row)
            dic['age']=self.calculate_age(dic['birthYear'],dic['birthMonth'],dic['birthDay'])

            if dic['playerId'] not in self.admin_ids:
                dic.pop('lastName',None)


            players.append(dic)
        if sort_by in ['height','weight']:
            players=sorted(players,key=lambda x:x.get(sort_by) or 0,reverse=True) #sort in descending order
        return players

    def search_by_player(self, player_id):

        query = "SELECT * FROM players WHERE playerId='{}'".format(player_id)
        result = self.cursor.execute(query).fetchall()
#
        player_data=self.convert_row_to_dict(result[0])
        player_data['age']=self.calculate_age(player_data['birth_date']) ## add age to the response

        if player_data['player_id'] not in self.admin_ids:
            player_data.pop('lastName',None)

        return player_data    

   

        
    def search_by_country(self, birth_country):

        query = "SELECT * FROM players WHERE birthCountry='{}'".format(birth_country)
        result = self.cursor.execute(query).fetchall()

        return result


    def convert_row_to_dict(self, row):
        dic = { self.columns[i]: row[i] for i in range(len(row)) }
        return dic


    def get_columns(self):
        self.cursor.execute("PRAGMA table_info(players)")
        columns = [column[1] for column in self.cursor.fetchall()]
        return columns
    
    def calculate_age(self,year,month,day):
        try:
            birth_date=date(int(year),int(month),int(day))
            today=datetime.today()
            age=today.year-birth_date.year
            return age
        except:
            return None