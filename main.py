	
from flask import Flask
from public import public
from admin import admin
from officer import officer
from expert import expert
from api import api

app=Flask(__name__,template_folder='template')

app.secret_key="abnn"
app.register_blueprint(public)
app.register_blueprint(admin,url_prefix='/admin')
app.register_blueprint(officer,url_prefix='/officer')
app.register_blueprint(api,url_prefix='/api')
app.register_blueprint(expert,url_prefix='/expert')


app.run(debug=True,port=5011,host="0.0.0.0") 