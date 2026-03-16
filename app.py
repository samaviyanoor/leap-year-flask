from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def check_leap():
    message = None
    if request.method == 'POST':
        year = int(request.form.get('year'))
        
    
        if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
            message = f"{year} is a Leap Year! 📅"
        else:
            message = f"{year} is not a Leap Year."
            
    return render_template('index.html', message=message)

if __name__ == '__main__':

    app.run(port=5000, debug=True)