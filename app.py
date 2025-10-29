from flask import Flask, render_template, request, jsonify
import string
import math

app = Flask(__name__)

def calculate_time(password: str):
    # fixed and robust implementation of your original logic
    punctuation = string.punctuation
    S = 0
    has_lower = any(c.islower() for c in password)
    has_upper = any(c.isupper() for c in password)
    has_digit = any(c.isdigit() for c in password)
    has_special = any(c in punctuation for c in password)

    if has_lower:
        S += 26
    if has_upper:
        S += 26
    if has_digit:
        S += 10
    if has_special:
        S += len(punctuation)  # 32 or 33 depending on platform; use actual punctuation length

    L = len(password)
    if S == 0 or L == 0:
        return { 'S': S, 'L': L, 'seconds': 0 }

    # combinations: S^L. Use math.pow for floats. Beware of huge numbers.
    combinations = math.pow(S, L)
    seconds = combinations / 1e9  # replicate your original R = 10**9
    return { 'S': S, 'L': L, 'seconds': seconds }

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/calculate', methods=['POST'])
def api_calculate():
    data = request.get_json() or {}
    password = data.get('password', '')
    result = calculate_time(password)
    # add human-readable breakdown
    seconds = result['seconds']
    def human_readable(sec):
        if sec <= 0:
            return 'Instant or not calculable'
        if sec < 60:
            return f"{sec:.6f} seconds"
        minutes = sec / 60
        if minutes < 60:
            return f"{minutes:.6f} minutes"
        hours = minutes / 60
        if hours < 24:
            return f"{hours:.6f} hours"
        days = hours / 24
        if days < 30:
            return f"{days:.6f} days"
        months = days / 30
        if months < 12:
            return f"{months:.6f} months"
        years = months / 12
        return f"{years:.6f} years"

    result['readable'] = human_readable(seconds)
    # original conditional outputs
    if seconds > 86400 and seconds < 2592000:
        result['note'] = f"Crack time in days: {seconds/86400:.6f} days"
    elif seconds >= 2592000:
        result['note'] = f"Crack time in months: {seconds/2592000:.6f} months"
    else:
        result['note'] = ''
    return jsonify(result)

if __name__ == '__main__':
    # dev server (not for production)
    app.run(host='0.0.0.0', port=8080, debug=True)