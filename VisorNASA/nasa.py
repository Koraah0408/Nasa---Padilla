import os
from datetime import datetime, date, timedelta
from flask import Flask, render_template, request, redirect, url_for, flash
import requests

app = Flask(__name__)
app.secret_key = "nasa_secret_key" # Opcional, necesario si queremos usar flash messages

# REGLA ESTRICTA DE AUTENTICACION
API_KEY = os.environ.get('NASA_KEY', 'DEMO_KEY')
BASE_URL = "https://api.nasa.gov/planetary/apod"
MIN_DATE = date(1995, 6, 16)

def parse_date(date_str):
    """Intenta parsear un string a fecha y validarlo"""
    try:
        parsed_date = datetime.strptime(date_str, "%Y-%m-%d").date()
        today = datetime.now().date()
        # Limitar fecha entre 16 jun 1995 y hoy
        if parsed_date < MIN_DATE:
            return MIN_DATE
        elif parsed_date > today:
            return today
        return parsed_date
    except (ValueError, TypeError):
        return None

@app.route("/")
def index():
    today = datetime.now().date()
    
    # Obtener y validar el parametro date de la URL
    date_str = request.args.get('date')
    target_date = parse_date(date_str)
    
    # Si no hay fecha o es invalida, por defecto usar hoy
    if not target_date:
        target_date = today

    # Para obtener la galería de los últimos 7 días y la principal de una vez:
    # Calculamos start_date (7 dias atras) y end_date (target_date)
    start_date = max(MIN_DATE, target_date - timedelta(days=6))
    
    params = {
        'api_key': API_KEY,
        'start_date': start_date.strftime("%Y-%m-%d"),
        'end_date': target_date.strftime("%Y-%m-%d"),
        'thumbs': 'True' # Solicitar miniatura si es video
    }
    
    try:
        response = requests.get(BASE_URL, params=params, timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            if not data:
                return render_error("No se encontraron datos para las fechas proporcionadas.")
            
            # El último elemento en la lista suele ser el end_date (target_date)
            # Pero en raras ocasiones si la imagen del dia de hoy no está lista, estara la de ayer.
            main_data = data[-1]
            actual_date_str = main_data.get('date')
            actual_date = datetime.strptime(actual_date_str, "%Y-%m-%d").date()
            
            # Ordenamos la lista al reves para mostrar de mas reciente a mas antiguo
            gallery_data = list(reversed(data))
            
            # Navegacion Next y Prev relativas a actual_date
            prev_date = actual_date - timedelta(days=1)
            next_date = actual_date + timedelta(days=1)

            can_prev = prev_date >= MIN_DATE
            can_next = next_date <= today
            
            return render_template(
                'index.html',
                main=main_data,
                gallery=gallery_data,
                current_date=actual_date.strftime("%Y-%m-%d"),
                prev_date=prev_date.strftime("%Y-%m-%d") if can_prev else None,
                next_date=next_date.strftime("%Y-%m-%d") if can_next else None,
                today_date=today.strftime("%Y-%m-%d"),
                min_date=MIN_DATE.strftime("%Y-%m-%d")
            )
        else:
            # Manejo de error de API (Ej: Rate limit exceeded)
            error_msg = response.json().get('error', {}).get('message', 'Error desconocido en la API de la NASA.')
            return render_error(f"Error {response.status_code}: {error_msg}")

    except requests.exceptions.RequestException as e:
        return render_error(f"Error de conexión con la API: {str(e)}")

def render_error(message):
    today = datetime.now().date()
    return render_template(
        'error.html', 
        error_message=message,
        today_date=today.strftime("%Y-%m-%d")
    )

if __name__ == '__main__':
    app.run(debug=True)
