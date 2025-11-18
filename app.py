from flask import Flask, render_template, redirect, url_for, flash, request
import requests

app = Flask(__name__)
app.secret_key = 'Tu_clave_secreta_aqui'
API_KEY = '2df3f0a71a7c4d579abe59b1d14cb833'
API_URL = 'https://api.spoonacular.com/recipes/complexSearch'

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/buscar', methods=['POST'])
def buscar_receta():
    receta_nombre = request.form.get('receta_nombre', '').strip().lower()

    if not receta_nombre:
        flash('Por favor, ingresa el nombre de una receta', 'error')
        return redirect(url_for('index'))
    
    try:
        response = requests.get(API_URL, params={
            'query': receta_nombre,
            'apiKey': API_KEY,
            'number': 1  
        })
        
        if response.status_code == 200:
            receta_data = response.json()
            
            if receta_data['results']:
                receta_info = receta_data['results'][0]

                receta_nutricional = {
                    'title': receta_info['title'],
                    'image': receta_info['image'],
                    'summary': receta_info.get('summary', 'Sin resumen disponible'),
                    'calories': receta_info.get('nutrition', {}).get('calories', 'No especificado'),
                    'carbs': receta_info.get('nutrition', {}).get('carbs', 'No especificado'),
                    'protein': receta_info.get('nutrition', {}).get('protein', 'No especificado'),
                    'fat': receta_info.get('nutrition', {}).get('fat', 'No especificado'),
                }

                return render_template('resultado.html', receta=receta_nutricional)
            else:
                flash('Receta no encontrada. Intenta con otro nombre.', 'error')
                return redirect(url_for('index'))
        else:
            flash('Error al buscar la receta', 'error')
            return redirect(url_for('index'))
    
    except requests.exceptions.RequestException as e:
        flash('Error al buscar la receta', 'error')
        return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)
