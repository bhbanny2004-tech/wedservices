from flask import flask
app=flask(__name__)
@app.route('/')
def home():
   return "welcome to cc"
if__name__=='__main__':
   app.run(host='0.0.0.0,port=5000)
