from flask import Flask, render_template, jsonify, request
import random

app = Flask(__name__)

# Estado do jogo
game_state = {
    'snake': [[10, 10]],
    'food': [15, 15],
    'direction': [1, 0],
    'next_direction': [1, 0],
    'score': 0,
    'game_over': False,
    'width': 20,
    'height': 20
}

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/game-state')
def get_game_state():
    return jsonify(game_state)

@app.route('/api/move', methods=['POST'])
def move():
    data = request.json
    direction = data.get('direction', [1, 0])

    if not (game_state['direction'][0] == -direction[0] and game_state['direction'][1] == -direction[1]):
        game_state['next_direction'] = direction

    head = game_state['snake'][0][:]
    head[0] += game_state['next_direction'][0]
    head[1] += game_state['next_direction'][1]
    
    game_state['direction'] = game_state['next_direction']
    
    # Verificar colisão com as paredes
    if (head[0] < 0 or head[0] >= game_state['width'] or 
        head[1] < 0 or head[1] >= game_state['height']):
        game_state['game_over'] = True
        return jsonify(game_state)
    
    if head in game_state['snake']:
        game_state['game_over'] = True
        return jsonify(game_state)
    
    game_state['snake'].insert(0, head)

    if head == game_state['food']:
        game_state['score'] += 10
        # Gerar nova comida
        while True:
            new_food = [random.randint(0, game_state['width']-1), 
                       random.randint(0, game_state['height']-1)]
            if new_food not in game_state['snake']:
                game_state['food'] = new_food
                break
    else:
        game_state['snake'].pop()
    
    return jsonify(game_state)

@app.route('/api/reset', methods=['POST'])
def reset():
    game_state['snake'] = [[10, 10]]
    game_state['food'] = [15, 15]
    game_state['direction'] = [1, 0]
    game_state['next_direction'] = [1, 0]
    game_state['score'] = 0
    game_state['game_over'] = False
    return jsonify(game_state)

if __name__ == '__main__':
    app.run(debug=True, port=5000)
