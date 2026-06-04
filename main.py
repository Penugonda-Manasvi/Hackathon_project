# main.py
from flask_swagger_ui import get_swaggerui_blueprint
from flask import Flask, jsonify,render_template
from config.settings import Config

# Database connection
import config.db

# Route imports
from routes.auth_routes import auth_bp
from routes.user_routes import user_bp
from routes.team_routes import team_bp
from routes.hackathon_routes import hackathon_bp
from routes.problem_routes import problem_bp
from routes.registration_routes import registration_bp
from routes.submission_routes import submission_bp
from routes.evaluation_routes import evaluation_bp
from routes.leaderboard_routes import leaderboard_bp


def create_app():
    app = Flask(__name__)

    # Load configuration
    app.config.from_object(Config)

    # Register Blueprints
    app.register_blueprint(auth_bp, url_prefix='/auth')
    app.register_blueprint(user_bp, url_prefix='/user')
    app.register_blueprint(team_bp, url_prefix='/team')
    app.register_blueprint(hackathon_bp, url_prefix='/hackathon')
    app.register_blueprint(problem_bp, url_prefix='/problem')
    app.register_blueprint(registration_bp, url_prefix='/registration')
    app.register_blueprint(submission_bp, url_prefix='/submission')
    app.register_blueprint(evaluation_bp, url_prefix='/evaluation')
    app.register_blueprint(leaderboard_bp,url_prefix='/leaderboard')

    @app.route('/')
    def home():
        return render_template('home.html')
    @app.route('/login')
    def login_page():
        return render_template('login.html')


    @app.route('/register')
    def register_page():
        return render_template('register.html')


    @app.route('/dashboard')
    def dashboard_page():
        return render_template('dashboard.html')


    @app.route('/admin')
    def admin_dashboard():
        return render_template('admin_dashboard.html')


    @app.route('/judge')
    def judge_dashboard():
        return render_template('judge_dashboard.html')


    @app.route('/hackathons')
    def hackathons_page():
        return render_template('hackathons.html')


    @app.route('/teams')
    def teams_page():
        return render_template('teams.html')


    @app.route('/submissions')
    def submissions_page():
        return render_template('submissions.html')


    @app.route('/leaderboard-page')
    def leaderboard_page():
        return render_template('leaderboard.html')
    @app.route('/admin_submissions')
    def admin_submissions():

        return render_template(
        'admin_submissions.html'
    )


    # @app.errorhandler(404)
    # def not_found(error):
    #     return render_template("404.html"),404

    # @app.errorhandler(500)
    # def server_error(error):
    #     return render_template("500.html"),500

    @app.route('/problems')
    def problems_page():
        return render_template('problems.html')
    SWAGGER_URL = '/swagger'
    API_URL = '/static/swagger.json'
    swaggerui_blueprint = get_swaggerui_blueprint(
        SWAGGER_URL,
        API_URL,
        config={
            'app_name': "Hackathon API"
        }
    )

    app.register_blueprint(swaggerui_blueprint, url_prefix=SWAGGER_URL)
    return app


app = create_app()

if __name__ == '__main__':
    app.run()