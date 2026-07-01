from flask import Flask, render_template, url_for, flash, redirect
from forms import RegistrationForm
from flask_behind_proxy import FlaskBehindProxy
from flask_debugtoolbar import DebugToolbarExtension
app = Flask(__name__)
proxied = FlaskBehindProxy(app)
app.config['SECRET_KEY'] = '5cf49ed7a710a16508128d3589197996'

app.debug = True
toolbar = DebugToolbarExtension(app)

@app.route("/register", methods=['GET', 'POST'])
def register():
  form = RegistrationForm()
  if form.validate_on_submit(): 
    flask(f'Account created for {form.username.data}!', 'success')
    return redirect(url_for('home'))
  return render_template('register.html', title='Register', form=form)

@app.route("/")
def hello_world():
  return "<p>Hello, World!</p>"

@app.route("/second_page")
def second_page():
  return render_template('second_page.html', subtitle='Second Page', text='This is the second page')

@app.route("/home")
def home():
  return render_template('home.html', subtitle='Home Page', text='This is the home page')


if __name__ == '__main__':
  app.run(debug=True, host="0.0.0.0")
