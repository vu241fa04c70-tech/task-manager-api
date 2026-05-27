from flask import Flask 
from config.database import init_db
from routes.auth_routes import auth_bp
from routes.task_route import task_bp
app=Flask(__name__)
app.config['SECRET_KEY'] = 'mysecretkey'
init_db(app)
app.register_blueprint(auth_bp,url_prefix='/api/auth')
app.register_blueprint(task_bp, url_prefix='/api/tasks')
@app.route('/')
def hello():
    return 'hello,world!'
app.run(debug=True)