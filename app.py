from flask import Flask, render_template, flash, redirect, url_for
from forms import RSVPForm

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your_secret_key_here'

@app.route('/')
def home():
    return render_template('layout/home.html')

@app.route('/rsvp', methods=['GET', 'POST'])
def rsvp():
    form = RSVPForm()
    if form.validate_on_submit():
        if form.will_attend.data:
            flash(f" Thanks {form.name.data}, we’ll see you at the event!", "success")
        else:
            flash(f" Sorry to miss you, {form.name.data}.", "warning")
        return redirect(url_for('home'))
    return render_template('layout/rsvp.html', form=form)

if __name__ == '__main__':
    app.run(debug=False)

