from flask import Flask, render_template, url_for, redirect, url_for

app = Flask(__name__, template_folder = 'templates')

@app.route('/')
def index():
    mylist = {10, 20, 30, 40, 50}
    return render_template('index.html', mylist=mylist)

@app.route('/others')
def others():
    sometext = "I am Arkar."
    return render_template('others.html', sometext=sometext)

@app.route('/redirect_endpoint')
def redirect_endpoint():
    return redirect(url_for('others'))

@app.template_filter('reverse_string')
def reverse_string(s):
    return s[::-1]

@app.template_filter('repeat_string')
def repeat_string(s, times=2):
    return s * times

@app.template_filter('alternate_case')
def alternate_case(s):
    return ''.join(c.lower() if i % 2 == 0 else c.upper() for i,c in enumerate(s))

if __name__ == '__main__':
    app.run(host='0.0.0.0', port = 5000, debug=True)