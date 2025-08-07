'''
n both apis dentify if admin making requestor not. id request from admin i need to present all data if it is from non admin return everything except last name
2.add age to existing response
3.sort the response based on either height or weight
'''


from flask import Flask, request, jsonify
import pandas as pd
import sqlite3


from sqlalchemy import create_engine
from player_service import PlayerService
import ollama

app = Flask(__name__)

# Load CSV file in pandas dataframe and create SQLite database
df = pd.read_csv('Player.csv')
engine = create_engine('sqlite:///player.db', echo=True)
df.to_sql('players', con=engine, if_exists='replace', index=False)

# Get all players
@app.route('/v1/players', methods=['GET'])
def get_players():

    sort_by=request.args.get('sort_by',default=None,type=str)
    player_service = PlayerService()
    result = player_service.get_all_players(sort_by=sort_by)
    return result

@app.route('/v1/players/<string:player_id>')
def query_player_id(player_id):
    is_admin=request.args.get('is_admin',default=False,type=bool)

    player_service = PlayerService()
    result = player_service.search_by_player(player_id,is_admin=is_admin)

    if len(result) == 0:
        return jsonify({"error": "No record found with player_id={}".format(player_id)})
    else:
        return jsonify(result)

@app.route('/v1/chat/list-models')
def list_models():
    return jsonify(ollama.list())

@app.route('/v1/chat', methods=['POST'])
def chat():
    # Process the data as needed
    response = ollama.chat(model='tinyllama', messages=[
        {
            'role': 'user',
            'content': 'Why is the sky blue?',
        },
    ])
    return jsonify(response), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8000, debug=True)
