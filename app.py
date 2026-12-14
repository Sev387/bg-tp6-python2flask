
#Importing modules slide 48-49

from flask import Flask, render_template, request, redirect, url_for,jsonify

#creating Flask application slide 98-100

app = Flask(__name__)

#storing people in a list 

persons=[
    {"nom": "nom-1", "prenom": "prenom-1", "points":5},
    {"nom": "nom-2", "prenom": "prenom-2", "points":10},
    {"nom": "nom-3", "prenom": "prenom-3", "points":15}
]


#defining route and displaying html template slide 103-108, slide 109-116

@app.route("/")
def index():
    lignes = len(persons)
    points = sum(person["points"] for person in persons)

    #returning data to the html template slide 137

    return render_template (
        "index.html",
        persons=persons,
        lignes=lignes,
        points=points
    )

#definint route slide 103-108

@app.route("/formAdd")
def formAdd():
    return render_template("formAdd.html")


#receive the data using POST form slide 130-135

@app.route("/appPerson", methods=["POST"])
def addPerson():
    nom = request.form["nom"].strip()
    prenom = request.form["prenom"].strip()
    points = int(request.form["points"])

    #adding a person to the list using append 

    persons.append({
        "nom":nom,
        "prenom":prenom,
        "points":points
    })

    return redirect(url_for("index"))

@app.route("/formDelete")
def formDelete():
    return render_template("formDelete.html")

@app.route("/deletePerson", methods=["POST"])
def deletePerson():
    id = int(request.form["id"])

    # checking if ID exists 

    if 1<= id <= len(persons):
        persons.pop(id - 1)

    return redirect(url_for("index"))

#returning Json data

@app.route("/dataJson")
def dataJson():
    lignes = len(persons)
    points = sum(person["points"] for person in persons)

    #returning JSON object containing the Variables 

    return jsonify({
        "persons":persons,
        "lignes":lignes,
        "points":points
    })

#running the flask application slides 56 and 88-92

if __name__ == "__main__":
    app.run(debug=True)


