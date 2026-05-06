from flask import Flask, render_template, request
import Helper

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST']) 
def index():
    error = None

    if request.method == 'POST':
        name = Helper.process_name(request.form.get('name', ''))
        surname = Helper.process_name(request.form.get('surname', ''))
        age = request.form.get('age', '')
        email = request.form.get('email', '')
        lang = request.form.get('language', 'en')

        error = (Helper.validate_name(name) or 
                 Helper.validate_name(surname) or 
                 Helper.validate_age(age) or 
                 Helper.validate_email(email))
        
        if not error:
            greeting = Helper.make_greeting(name, lang)
            analysis = Helper.analyze_user(name, surname, age, email)
            return render_template('result.html', greeting=greeting, data=analysis)
        
    
    return render_template('index.html', error=error)

if __name__ == '__main__':
    app.run(debug=True)