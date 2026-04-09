from flask import Flask, render_template

app = Flask(__name__)

@app.route('/sonlar')
def sonlar_statistika():
    sonlar = [14, 8, 33, 5, 71, 22, 9, 46]

    katta = max(sonlar)
    kichik = min(sonlar)
    yigindi = sum(sonlar)
    orta = yigindi / len(sonlar)

    return render_template("statistika.html",
                           katta=katta,
                           kichik=kichik,
                           yigindi=yigindi,
                           orta=orta)

if __name__ == "__main__":
    app.run(debug=True)
