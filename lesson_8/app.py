from flask import Flask, render_template, request

app = Flask(__name__)

tours = [
    {
        'name': 'Прогулянка старим Львовом',
        'city': 'Львів',
        'description': 'Екскурсія площею Ринок, старими двориками та вулицями міста.',
        'price': 450,
        'date': '16.01.2027'
    },
    {
        'name': 'Таємниці Подолу',
        'city': 'Київ',
        'description': 'Пішохідний тур Андріївським узвозом і Контрактовою площею.',
        'price': 500,
        'date': '23.01.2027'
    },
    {
        'name': 'Майстер-клас з петриківського розпису',
        'city': 'Дніпро',
        'description': 'Вчимося базових мазків і розписуємо дерев\'яну тарілку.',
        'price': 650,
        'date': '30.01.2027'
    },
    {
        'name': 'Майстер-клас з гончарства',
        'city': 'Полтава',
        'description': 'Робота на гончарному крузі та створення власної чашки.',
        'price': 700,
        'date': '06.02.2027'
    }
]


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/tours')
def tours_page():
    return render_template('tours.html', tours=tours)


@app.route('/booking', methods=['GET', 'POST'])
def booking():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        tour = request.form['tour']
        people = request.form['people']
        return render_template('booking.html', success=True, name=name,
                               email=email, tour=tour, people=people)

    return render_template('booking.html', tours=tours)


@app.route('/about')
def about():
    return render_template('about.html')


if __name__ == '__main__':
    app.run(debug=True)
