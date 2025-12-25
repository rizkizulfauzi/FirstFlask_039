from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
 
    hasil = None
    
    if request.method == 'POST':
    
        nama = request.form.get('input_nama')
        gender = request.form.get('input_gender')
        umur = request.form.get('input_umur')
        
        hasil = {
            "nama": nama,
            "gender": gender,
            "umur": umur
        }
    
    return render_template('index.html', data=hasil)

if __name__ == '__main__':
    app.run(debug=True)